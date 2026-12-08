"""Shared helpers for the harness hooks. Python 3.9 or later, standard library only."""
import os
import re
from pathlib import Path


def project_dir() -> Path:
    return Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())


def frontmatter(text: str) -> dict:
    """The top-level `key: value` pairs of a YAML frontmatter. Empty if there is none."""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    data = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith((" ", "-", "#")):
                k, v = line.split(":", 1)
                data[k.strip()] = v.strip()
    return data


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def work_items(root: Path):
    """(path, frontmatter, text) for each work item. Files that start with _ or . are skipped."""
    work = root / "harness" / "work"
    if not work.is_dir():
        return
    for path in sorted(work.glob("*.md")):
        if path.name.startswith(("_", ".")):
            continue
        text = read(path)
        yield path, frontmatter(text), text


ARTIFACTS = {
    "prototype": ["brief", "plan"],
    "product": ["brief", "requirements", "plan", "release-checklist"],
}
PHASE_OF = {"brief": "discovery", "requirements": "requirements", "plan": "design", "release-checklist": "release"}


def lifecycle(root: Path) -> dict:
    """The lifecycle state from docs/product/*.md. See harness/LIFECYCLE.md."""
    product = root / "docs" / "product"
    brief = frontmatter(read(product / "brief.md"))
    track = brief.get("track") or "product"
    if track not in ARTIFACTS:
        track = "product"
    states = {}
    for name in ARTIFACTS[track]:
        meta = frontmatter(read(product / f"{name}.md"))
        states[name] = meta.get("status", "missing") if meta else "missing"
    nxt = next((n for n in ARTIFACTS[track] if states[n] != "approved"), None)
    # The plan is the last artifact that slice work needs; the release checklist comes after the build.
    build_ready = all(states[n] == "approved" for n in ARTIFACTS[track] if n != "release-checklist")
    if nxt == "release-checklist" and build_ready:
        phase = "build or release"
    elif nxt:
        phase = PHASE_OF[nxt]
    else:
        phase = "improve"
    return {"track": track, "states": states, "phase": phase, "build_ready": build_ready}
