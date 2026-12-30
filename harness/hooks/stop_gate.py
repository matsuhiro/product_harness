#!/usr/bin/env python3
"""Stop hook: the agent must not stop before it completes the loop.

The hook blocks (exit code 2) when:
  - a work item has `status: done` but no retrospective file in harness/retros/ (INV-002), or
  - there are uncommitted changes (or no git) and scripts/verify shows a failure (INV-001).
If `stop_hook_active` is true, the hook does nothing, so that it cannot loop.
Set HARNESS_STOP_VERIFY=0 to skip scripts/verify in this hook.
"""
import json
import os
import subprocess
import sys

sys.dont_write_bytecode = True
from _lib import clean_env, project_dir, work_items  # noqa: E402

IGNORED = ("harness/events.jsonl",)


def has_uncommitted_changes(root) -> bool:
    try:
        res = subprocess.run(["git", "status", "--porcelain"], cwd=root, env=clean_env(),
                             capture_output=True, text=True, timeout=20)
    except Exception:
        return True
    if res.returncode != 0:
        return True  # No git: we cannot tell, so run scripts/verify.
    return any(line[3:].strip() not in IGNORED for line in res.stdout.splitlines())


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    if data.get("stop_hook_active"):
        return 0
    root = project_dir(data)
    problems = []
    retros = root / "harness" / "retros"
    for path, meta, _ in work_items(root):
        if meta.get("status") == "done" and not (retros / path.name).exists():
            problems.append(f"Work item {path.stem} is done, but it has no retrospective. "
                            f"Use the retro skill to make harness/retros/{path.name} (INV-002).")
    verify = root / "scripts" / "verify"
    if os.environ.get("HARNESS_STOP_VERIFY", "1") != "0" and verify.exists() and has_uncommitted_changes(root):
        try:
            # scripts/harness-check reads CLAUDE_PROJECT_DIR before its own location.
            env = clean_env(CLAUDE_PROJECT_DIR=str(root))
            res = subprocess.run([str(verify)], cwd=root, env=env, capture_output=True, text=True, timeout=600)
            if res.returncode != 0:
                tail = "\n".join((res.stdout + res.stderr).strip().splitlines()[-40:])
                problems.append("scripts/verify shows a failure. Correct it before you stop (INV-001).\n" + tail)
        except subprocess.TimeoutExpired:
            problems.append("scripts/verify did not finish in 10 minutes.")
        except OSError as exc:
            problems.append(f"Cannot run scripts/verify: {exc}")
    if problems:
        print("[harness] " + "\n[harness] ".join(problems), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
