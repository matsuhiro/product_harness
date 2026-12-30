#!/usr/bin/env python3
"""PostToolUse hook (Edit|Write): fast checks of the file that changed.

Built-in checks: Python syntax, JSON syntax, shell syntax, SKILL.md frontmatter, the OKF
frontmatter of knowledge concepts in docs/knowledge/, and the frontmatter of work items.
Add project checks in harness/fast-checks.txt as `<glob> => <command with {file}>`.
On success the hook shows nothing. On failure it shows only the errors and exits with 2.
"""
import fnmatch
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from _lib import frontmatter, project_dir, read  # noqa: E402

KNOWLEDGE_KEYS = ["type", "title", "description", "owner", "status", "generated", "sources"]
WORK_KEYS = ["id", "title", "kind", "status", "size"]
WORK_STATUSES = ("in_progress", "review", "done", "cancelled")


def check_skill(path: Path, text: str) -> list:
    meta = frontmatter(text)
    if not meta:
        return ["SKILL.md has no frontmatter. Add name and description between two --- lines."]
    errs = []
    name = meta.get("name", "")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name):
        errs.append("Use only lowercase letters, digits, and hyphens in the name (64 characters or less).")
    elif name != path.parent.name:
        errs.append(f"The name '{name}' is not the same as the folder name '{path.parent.name}'.")
    desc = meta.get("description", "")
    if not desc:
        errs.append("There is no description. Write when to use the skill.")
    elif len(desc) > 1024:
        errs.append("The description has more than 1024 characters.")
    return errs


def check(root: Path, path: Path) -> list:
    rel = path.relative_to(root).as_posix() if path.is_relative_to(root) else path.as_posix()
    errs = []
    head = read(path)[:64]
    if path.suffix == ".py" or (path.suffix == "" and head.startswith("#!/usr/bin/env python3")):
        try:
            compile(path.read_bytes(), str(path), "exec")
        except (SyntaxError, ValueError) as exc:
            errs.append(f"Python syntax error: {exc}")
    if path.suffix == ".json":
        try:
            json.loads(read(path))
        except ValueError as exc:
            errs.append(f"JSON syntax error: {exc}")
    if path.suffix == ".sh" or (path.suffix == "" and head.startswith(("#!/usr/bin/env bash", "#!/bin/bash"))):
        res = subprocess.run(["bash", "-n", str(path)], capture_output=True, text=True)
        if res.returncode != 0:
            errs.append(res.stderr.strip())
    text = read(path) if path.suffix == ".md" else ""
    if path.name == "SKILL.md" and "/templates/" not in f"/{rel}" and "/skeleton/" not in f"/{rel}":
        errs += check_skill(path, text)
    if rel.startswith("docs/knowledge/") and path.suffix == ".md" and path.name not in ("index.md", "log.md"):
        meta = frontmatter(text)
        missing = [k for k in KNOWLEDGE_KEYS if not meta.get(k) and not re.search(rf"^{k}:\s*\n\s+-", text, re.M)]
        if missing:
            errs.append("Knowledge metadata (OKF) is missing: " + ", ".join(missing) + ". See harness/templates/knowledge-concept.md.")
    if rel.startswith("harness/work/") and path.suffix == ".md" and not path.name.startswith(("_", ".")):
        meta = frontmatter(text)
        missing = [k for k in WORK_KEYS if not meta.get(k)]
        if missing:
            errs.append("Work item frontmatter is missing: " + ", ".join(missing) + " (harness/WORK-CYCLE.md).")
        elif meta.get("status") not in WORK_STATUSES:
            errs.append(f"status must be one of {', '.join(WORK_STATUSES)}, not '{meta.get('status')}'.")
    errs += project_checks(root, rel)
    return errs


def project_checks(root: Path, rel: str) -> list:
    errs = []
    for line in read(root / "harness" / "fast-checks.txt").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or " => " not in line:
            continue
        glob, command = (s.strip() for s in line.split(" => ", 1))
        if not fnmatch.fnmatch(rel, glob):
            continue
        cmd = command.replace("{file}", shlex.quote(rel))
        try:
            res = subprocess.run(cmd, shell=True, cwd=root, capture_output=True, text=True, timeout=60)
        except subprocess.TimeoutExpired:
            errs.append(f"{command}: did not finish in 60 seconds.")
            continue
        if res.returncode != 0:
            out = (res.stdout + res.stderr).strip().splitlines()[-20:]
            errs.append(f"{command}:\n" + "\n".join(out))
    return errs


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    file_path = (data.get("tool_input") or {}).get("file_path")
    if not file_path:
        return 0
    root = project_dir({"cwd": str(Path(file_path).parent)}).resolve()  # the checkout of the file
    path = Path(file_path)
    if not path.is_absolute():
        path = root / path
    path = path.resolve()
    if not path.is_file():
        return 0
    errs = check(root, path)
    if errs:
        print(f"[harness] The check of {path.name} found errors:\n- " + "\n- ".join(errs), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
