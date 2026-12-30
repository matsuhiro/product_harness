"""Shared helpers for the harness hooks. Python 3.9 or later, standard library only."""
import os
import re
import subprocess
from pathlib import Path


def clean_env(**more) -> dict:
    """The environment without GIT_DIR and similar variables: they make git answer for a different repository."""
    return {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, **more}


def git_dirs(folder):
    """The top folder of the checkout, its git folder, and the git folder that all worktrees share, or None."""
    try:
        # The guard has 10 seconds in total. If git is slow, use the project folder in time.
        res = subprocess.run(["git", "rev-parse", "--show-toplevel", "--git-dir", "--git-common-dir"],
                             cwd=folder, env=clean_env(), capture_output=True, text=True, timeout=2)
    except Exception:
        return None
    lines = res.stdout.splitlines()
    if res.returncode != 0 or len(lines) != 3:
        return None
    # The git folders can be relative to `folder`.
    return Path(lines[0]), Path(folder, lines[1]).resolve(), Path(folder, lines[2]).resolve()


def has_rules(patterns: Path) -> bool:
    """True if the file has a guard pattern."""
    return any(" => " in line and not line.lstrip().startswith("#") for line in read(patterns).splitlines())


def project_dir(data=None) -> Path:
    """The checkout in which the agent works. `data` is the input of the hook.

    CLAUDE_PROJECT_DIR can be the main checkout while the agent works in a worktree. If `cwd` is in a
    linked worktree of the same repository, use that worktree. Its guard patterns then replace the patterns
    of the project folder. In all other cases, and if the worktree has no guard pattern, use the project folder.
    """
    project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    cwd = data.get("cwd") if isinstance(data, dict) else None
    here = git_dirs(cwd) if cwd else None
    if not here or here[1] == here[2] or not has_rules(here[0] / "harness" / "guard-patterns.txt"):
        return project  # not a git checkout, the main checkout, or a worktree without the harness
    start = git_dirs(project)
    return here[0] if start and start[2] == here[2] else project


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
