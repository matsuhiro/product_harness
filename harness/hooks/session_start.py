#!/usr/bin/env python3
"""SessionStart hook: show the state of the harness in a few lines.

It shows the work items in progress (with their handoff), the items that wait for the
owner's feedback, the lifecycle phase, and the counts of open questions, learning
candidates, and harness-check results. If there is nothing to report, it shows nothing.
"""
import json
import re
import subprocess
import sys

sys.dont_write_bytecode = True  # no __pycache__ in the repository
from _lib import clean_env, lifecycle, project_dir, read, work_items  # noqa: E402


def section(text: str, heading: str, max_lines: int = 6) -> list:
    out, inside = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line[3:].strip().startswith(heading)
            continue
        if inside and line.strip() and not line.strip().startswith("<!--"):
            out.append(line.rstrip())
    return out[:max_lines]


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    if not isinstance(data, dict):
        data = {}
    root = project_dir(data)
    harness = root / "harness"
    if not harness.is_dir():
        return 0
    out = []
    for path, meta, text in work_items(root):
        title = meta.get("title", "")
        if meta.get("status") == "review":
            out.append(f"[harness] Waiting for the owner's feedback: {path.stem} {title}".rstrip())
            out.append("  Ask the owner for feedback on the demo (harness/WORK-CYCLE.md).")
        elif meta.get("status") == "in_progress":
            out.append(f"[harness] Work in progress: {path.stem} {title}".rstrip())
            for line in section(text, "Handoff"):
                out.append(f"  {line}")

    if (root / "docs" / "product").is_dir():
        lc = lifecycle(root)
        states = ", ".join(f"{k} {v}" for k, v in lc["states"].items())
        out.append(f"[harness] Lifecycle: track {lc['track']}, phase {lc['phase']} ({states}).")

    # The client can omit the model. A suffix such as [1m] is not part of the model ID.
    model = str(data.get("model") or "").split("[")[0]
    if model and not re.search(rf"(?<![\w-]){re.escape(model)}(?![\w-])", read(harness / "HARNESS.md")):
        out.append(f"[harness] The model ID {model} is not in harness/HARNESS.md. Tell the owner. "
                   "Add it to \"Model and versions\", and do step 8 of the harness-gardening skill at the next gardening.")

    counts = []
    oq = read(harness / "state" / "open-questions.md")
    n = sum(1 for l in oq.splitlines() if l.startswith("| Q-") and "| open" in l)
    if n:
        counts.append(f"{n} open questions")
    inbox = read(harness / "learnings" / "inbox.md")
    n = sum(1 for l in inbox.splitlines() if re.match(r"^### L-\d+", l))
    if n:
        counts.append(f"{n} learning candidates without a decision")
    check = root / "scripts" / "harness-check"
    if check.exists():
        try:
            env = clean_env(CLAUDE_PROJECT_DIR=str(root))  # harness-check reads it first
            res = subprocess.run([sys.executable, str(check), "--summary"], cwd=root, env=env,
                                 capture_output=True, text=True, timeout=30)
            summary = res.stdout.strip()
            if summary and not summary.endswith("OK"):
                counts.append(summary)
        except Exception:
            pass
    if counts:
        out.append("[harness] " + " / ".join(counts))
    if out:
        print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
