#!/usr/bin/env python3
"""UserPromptSubmit hook: record the prompts that can be corrections.

The hook adds {"type": "correction", ...} to harness/events.jsonl (git ignores it).
The match is not strict on purpose: the retrospective counts only the real corrections.
The hook never blocks the prompt and shows nothing. Add patterns (one regular expression
on each line) in harness/correction-patterns.txt.
"""
import datetime
import json
import re
import sys

sys.dont_write_bytecode = True
from _lib import project_dir, read  # noqa: E402

DEFAULT_PATTERNS = [
    r"違う", r"ちがう", r"そうじゃな", r"そうではな", r"間違", r"やり直", r"ではなく",
    r"じゃなくて", r"戻して", r"元に戻", r"やめて", r"不要", r"勝手に",
    r"\bno\b", r"\bwrong\b", r"\binstead\b", r"\bdon'?t\b", r"\bnot that\b", r"\brevert\b",
]


def patterns(root) -> list:
    pats = list(DEFAULT_PATTERNS)
    for line in read(root / "harness" / "correction-patterns.txt").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            pats.append(line)
    return pats


def owner_text(prompt: str) -> str:
    """Only the text that the owner wrote.

    The client and its agents send text in blocks with a hyphen in the tag name, for example
    <system-reminder>, <task-notification>, <agent-message>, or <create-pr-command>. Remove them.
    An agent report can quote its own closing tag, so ignore all of a prompt that starts with one.
    `[^<>]*` keeps the search fast on a long prompt.
    """
    if prompt.lstrip().startswith("<agent-message"):
        return ""
    return re.sub(r"<([a-z][a-z0-9]*(?:-[a-z0-9]+)+)(?=[\s/>])[^<>]*>.*?(?:</\1>|\Z)", "", prompt, flags=re.S).strip()


def main() -> int:
    try:
        data = json.load(sys.stdin)
        root = project_dir(data)
        prompt = owner_text(str(data.get("prompt", "")))
        if not prompt or not (root / "harness").is_dir():
            return 0
        found = False
        for p in patterns(root):
            try:
                if re.search(p, prompt, re.I):
                    found = True
                    break
            except re.error:
                continue
        if not found:
            return 0
        event = {
            "type": "correction",
            "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "session_id": data.get("session_id", ""),
            "text": prompt[:500],
        }
        with open(root / "harness" / "events.jsonl", "a", encoding="utf-8") as fh:
            fh.write(json.dumps(event, ensure_ascii=False) + "\n")
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
