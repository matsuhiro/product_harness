#!/usr/bin/env python3
"""PreToolUse hook (Bash): refuse a command that a pattern in harness/guard-patterns.txt finds.

Each line of guard-patterns.txt is `<regular expression> => <reason and a safe alternative>`.
Lines that start with # are comments. If a pattern finds the command, the hook writes the
reason to stderr and exits with 2: the command does not run, and the agent sees the reason.
"""
import json
import re
import sys

sys.dont_write_bytecode = True
from _lib import project_dir, read  # noqa: E402


def load_rules(root) -> list:
    rules = []
    for line in read(root / "harness" / "guard-patterns.txt").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        regex, _, reason = line.partition(" => ")
        rules.append((regex.strip(), reason.strip() or "The harness does not permit this command."))
    return rules


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    if data.get("tool_name") != "Bash":
        return 0
    command = str((data.get("tool_input") or {}).get("command", ""))
    for regex, reason in load_rules(project_dir(data)):
        try:
            if re.search(regex, command):
                print(f"[harness] Refused: {reason}\n  Pattern: {regex}", file=sys.stderr)
                return 2
        except re.error:
            continue
    return 0


if __name__ == "__main__":
    sys.exit(main())
