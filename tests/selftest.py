#!/usr/bin/env python3
"""Self-test of the harness template. scripts/verify runs it (harness/app-checks.txt).

Each check makes its condition true on a scratch copy and also checks the negative case
(PRINCIPLES §4). It uses only the Python standard library and never writes into this repository.
On success it shows nothing. On failure it shows each failed check and exits with 1.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
TEMPLATE = Path(__file__).absolute().parent.parent
PY = sys.executable
failures = []


def check(name: str, condition: bool, detail: str = ""):
    if not condition:
        failures.append(f"{name}{': ' + detail.strip()[-600:] if detail else ''}")


def run(cmd, cwd, stdin=None, env=None):
    e = dict(os.environ)
    e.pop("CLAUDE_PROJECT_DIR", None)
    e.update(env or {})
    return subprocess.run(cmd, cwd=cwd, input=stdin, capture_output=True, text=True, env=e, timeout=300)


def hook(app: Path, name: str, payload: dict, env=None):
    return run([PY, str(app / "harness" / "hooks" / name)], app, json.dumps(payload),
               dict({"CLAUDE_PROJECT_DIR": str(app)}, **(env or {})))


def harness_check(app: Path, *args):
    return run([PY, str(app / "scripts" / "harness-check"), *args], app, env={"CLAUDE_PROJECT_DIR": str(app)})


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


WORK = """---
id: {id}
title: Test item
kind: {kind}
status: {status}
size: small
---

# Test item

## Work definition

- Acceptance criteria (3 to 7, each one testable):
  - {box} The test passes

## Feedback

{feedback}
"""


def test_new_app(tmp: Path) -> Path:
    app = tmp / "demo-app"
    res = run([PY, str(TEMPLATE / "scripts" / "new-app"), str(app), "--name", "demo-app", "--owner", "tester"], tmp)
    check("new-app exits with 0", res.returncode == 0, res.stdout + res.stderr)
    for relp in ["AGENTS.md", "CLAUDE.md", "harness/INVARIANTS.md", "harness/LIFECYCLE.md", "scripts/verify",
                 ".agents/skills/work-start/SKILL.md", ".claude/settings.json", "harness/template.json",
                 "docs/decisions/judgment-criteria.md", "harness/hooks/_lib.py"]:
        check(f"new-app writes {relp}", (app / relp).exists())
    check("new-app keeps the skills symlink", (app / ".claude" / "skills").is_symlink())
    check("new-app does not copy the skeleton", not (app / "harness" / "skeleton").exists())
    check("new-app does not copy new-app", not (app / "scripts" / "new-app").exists())
    agents = (app / "AGENTS.md").read_text(encoding="utf-8")
    check("AGENTS.md has the name and the core block", "# demo-app" in agents and "## How to work" in agents, agents[:400])
    check("AGENTS.md has no placeholder", "{{" not in agents)
    inv = (app / "harness" / "INVARIANTS.md").read_text(encoding="utf-8")
    check("INVARIANTS.md has the core invariants", "## INV-009" in inv)
    jc = (app / "docs" / "decisions" / "judgment-criteria.md").read_text(encoding="utf-8")
    check("generic criteria are imported", "### JC-1:" in jc and "### JC-8:" in jc and "### JC-7:" not in jc and "Imported from the harness template" in jc)
    info = json.loads((app / "harness" / "template.json").read_text(encoding="utf-8"))
    check("template.json names the version", info.get("version") == (TEMPLATE / "harness" / "VERSION").read_text().strip())
    check("template.json has no template path", "template_path" not in info and info.get("applied_permissions"))
    local = json.loads((app / "harness" / "template.local.json").read_text(encoding="utf-8"))
    check("template.local.json names the template", local.get("template_path") == str(TEMPLATE))
    check("template.local.json is git-ignored", "harness/template.local.json" in (app / ".gitignore").read_text(encoding="utf-8"))
    check("the CI workflow comes from the skeleton", (app / ".github" / "workflows" / "harness-verify.yml").exists())
    check("CLAUDE.md has the core block", "@AGENTS.md" in (app / "CLAUDE.md").read_text(encoding="utf-8"))
    res = harness_check(app)
    check("harness-check of a new app has no ERROR", res.returncode == 0, res.stdout + res.stderr)
    res = run(["bash", str(app / "scripts" / "verify")], app, env={"CLAUDE_PROJECT_DIR": str(app)})
    check("verify of a new app exits with 0", res.returncode == 0, res.stdout + res.stderr)
    res = run([PY, str(TEMPLATE / "scripts" / "new-app"), str(app)], tmp)
    check("new-app refuses a folder with a harness", res.returncode == 2, res.stdout + res.stderr)
    res = run([PY, str(TEMPLATE / "scripts" / "new-app"), str(TEMPLATE.parent), "--no-git"], tmp)
    check("new-app refuses a parent of the template", res.returncode == 2, res.stdout + res.stderr)
    return app


def test_existing_project(tmp: Path):
    proj = tmp / "existing"
    write(proj / "AGENTS.md", "# Existing rules\n")
    write(proj / ".claude" / "settings.json", json.dumps({"permissions": {"allow": ["Bash(npm test)"]}}))
    res = run([PY, str(TEMPLATE / "scripts" / "new-app"), str(proj), "--no-git"], tmp)
    check("new-app reports a conflict in an existing project", res.returncode == 1 and "AGENTS.md" in res.stdout, res.stdout)
    check("new-app keeps the existing AGENTS.md", (proj / "AGENTS.md").read_text() == "# Existing rules\n")
    settings = json.loads((proj / ".claude" / "settings.json").read_text())
    check("new-app merges the settings", "Bash(npm test)" in settings["permissions"]["allow"] and "Stop" in settings.get("hooks", {}))
    write(proj / "scripts" / "build.sh", "echo build\n")
    res = harness_check(proj, "--changed-app-files")
    check("changed-app-files without git lists the application files", "scripts/build.sh" in res.stdout, res.stdout + res.stderr)


def test_hooks(app: Path):
    res = hook(app, "guard_bash.py", {"tool_name": "Bash", "tool_input": {"command": "git push --force origin main"}})
    check("guard refuses a force push", res.returncode == 2 and "Refused" in res.stderr, res.stderr)
    res = hook(app, "guard_bash.py", {"tool_name": "Bash", "tool_input": {"command": "git push origin main"}})
    check("guard permits a normal push", res.returncode == 0, res.stderr)
    for command in ["rm -rf ~", "git -C x push -f", "rm -r -f /", 'rm -rf "$HOME"', "rm --recursive --force ~/",
                    "git push -fu origin a", "git reset --hard HEAD", "git clean -fd"]:
        res = hook(app, "guard_bash.py", {"tool_name": "Bash", "tool_input": {"command": command}})
        check(f"guard refuses: {command}", res.returncode == 2, res.stderr)
    for command in ["rm -rf ./build", "rm -rf ~/projects/x", "git push --force-with-lease", "git push --follow-tags"]:
        res = hook(app, "guard_bash.py", {"tool_name": "Bash", "tool_input": {"command": command}})
        check(f"guard permits: {command}", res.returncode == 0, res.stderr)

    bad = app / "broken.json"
    bad.write_text("{not json", encoding="utf-8")
    res = hook(app, "fast_check.py", {"tool_input": {"file_path": str(bad)}})
    check("fast_check finds a JSON error", res.returncode == 2 and "JSON" in res.stderr, res.stderr)
    bad.write_text("{}", encoding="utf-8")
    res = hook(app, "fast_check.py", {"tool_input": {"file_path": str(bad)}})
    check("fast_check passes valid JSON", res.returncode == 0, res.stderr)
    bad.unlink()
    skill = app / ".agents" / "skills" / "my-skill" / "SKILL.md"
    write(skill, "---\nname: other-name\ndescription: x\n---\n")
    res = hook(app, "fast_check.py", {"tool_input": {"file_path": str(skill)}})
    check("fast_check finds a skill name error", res.returncode == 2, res.stderr)
    shutil.rmtree(skill.parent)
    concept = app / "docs" / "knowledge" / "thing.md"
    write(concept, "---\ntype: Reference\ntitle: Thing\n---\n# Thing\n")
    res = hook(app, "fast_check.py", {"tool_input": {"file_path": str(concept)}})
    check("fast_check finds missing knowledge metadata", res.returncode == 2 and "owner" in res.stderr, res.stderr)
    concept.unlink()

    res = hook(app, "capture_correction.py", {"prompt": "違う、そうじゃない", "session_id": "s1"})
    events = app / "harness" / "events.jsonl"
    check("capture_correction records a correction", events.exists() and "違う" in events.read_text(encoding="utf-8"))
    before = events.read_text(encoding="utf-8")
    hook(app, "capture_correction.py", {"prompt": "<task-notification>wrong</task-notification>"})
    hook(app, "capture_correction.py", {"prompt": "Please add a login page."})
    hook(app, "capture_correction.py", {"prompt": "<create-pr-command>\nDo not pass --draft, no.\n</create-pr-command>"})
    hook(app, "capture_correction.py", {"prompt": "<agent-message from=\"a\">It quotes </agent-message>, wrong.\n</agent-message>"})
    check("capture_correction ignores notices and normal prompts", events.read_text(encoding="utf-8") == before)
    hook(app, "capture_correction.py", {"prompt": "<create-pr-command>\nCreate it.\n</create-pr-command>\nやり直して"})
    check("capture_correction keeps the owner's text after a client block", "やり直して" in events.read_text(encoding="utf-8"))

    item = app / "harness" / "work" / "20990101-test.md"
    write(item, WORK.format(id="20990101-test", kind="chore", status="done", box="[x]", feedback="OK"))
    res = hook(app, "stop_gate.py", {}, {"HARNESS_STOP_VERIFY": "0"})
    check("stop_gate blocks a done item without a retrospective", res.returncode == 2 and "retrospective" in res.stderr, res.stderr)
    res = hook(app, "stop_gate.py", {"stop_hook_active": True}, {"HARNESS_STOP_VERIFY": "0"})
    check("stop_gate does nothing when stop_hook_active", res.returncode == 0)
    write(app / "harness" / "retros" / "20990101-test.md", "# Retrospective\n")
    res = hook(app, "stop_gate.py", {}, {"HARNESS_STOP_VERIFY": "0"})
    check("stop_gate passes with the retrospective", res.returncode == 0, res.stderr)

    write(item, WORK.format(id="20990101-test", kind="chore", status="review", box="[x]", feedback=""))
    res = hook(app, "session_start.py", {})
    check("session_start shows an item in review", "Waiting for the owner's feedback: 20990101-test" in res.stdout, res.stdout)
    check("session_start is silent about the model when the client does not send it", "model ID" not in res.stdout, res.stdout)
    res = hook(app, "session_start.py", {"model": "test-model-5[1m]"})
    check("session_start shows a model that HARNESS.md does not have", "model ID test-model-5 is not" in res.stdout, res.stdout)
    harness_md = app / "harness" / "HARNESS.md"
    before = harness_md.read_text(encoding="utf-8")
    harness_md.write_text(before + "\nTest Model 5.5 (test-model-5-5)\n", encoding="utf-8")
    res = hook(app, "session_start.py", {"model": "test-model-5"})
    check("session_start does not accept a longer model ID", "model ID test-model-5 is not" in res.stdout, res.stdout)
    res = hook(app, "session_start.py", {"model": "test-model-5-5"})
    check("session_start is silent about a known model", "model ID" not in res.stdout, res.stdout)
    harness_md.write_text(before, encoding="utf-8")
    res = hook(app, "session_start.py", {})
    check("session_start shows the lifecycle", "Lifecycle: track product, phase discovery" in res.stdout, res.stdout)
    item.unlink()
    (app / "harness" / "retros" / "20990101-test.md").unlink()


def test_harness_check(app: Path):
    item = app / "harness" / "work" / "20990102-cycle.md"
    write(item, WORK.format(id="20990102-cycle", kind="chore", status="done", box="[x]", feedback=""))
    res = harness_check(app, "--quiet")
    check("cycle: done without feedback is an ERROR", res.returncode == 1 and "Feedback section is missing or empty" in res.stdout, res.stdout)
    write(item, WORK.format(id="20990102-cycle", kind="chore", status="done", box="[x]", feedback="").split("## Feedback")[0])
    res = harness_check(app, "--quiet")
    check("cycle: done without a Feedback section is an ERROR", res.returncode == 1 and "Feedback section is missing" in res.stdout, res.stdout)
    write(item, WORK.format(id="20990102-cycle", kind="chore", status="review", box="[ ]", feedback=""))
    res = harness_check(app, "--quiet")
    check("cycle: an unchecked criterion in review is an ERROR", res.returncode == 1 and "not checked" in res.stdout, res.stdout)
    write(item, WORK.format(id="20990102-cycle", kind="slice", status="in_progress", box="[ ]", feedback=""))
    res = harness_check(app, "--quiet")
    check("lifecycle: slice work before the approvals is a WARN", res.returncode == 0 and "WARN  lifecycle" in res.stdout, res.stdout)
    item.unlink()

    brief = app / "docs" / "product" / "brief.md"
    write(brief, "---\nartifact: brief\nstatus: approved\napproved_by: agent\napproved_at:\ntrack: prototype\n---\n# Brief\n")
    res = harness_check(app, "--quiet")
    check("lifecycle: an approval without a human actor is a WARN", "approved_by (human:<id>)" in res.stdout, res.stdout)
    brief.unlink()

    key = "AKIA" + "ABCDEFGHIJKLMNOP"
    leak = app / "config.txt"
    write(leak, f"key = {key}\n")
    res = harness_check(app, "--quiet")
    check("secret: a key pattern is an ERROR", res.returncode == 1 and "secret" in res.stdout, res.stdout)
    write(leak, f"key = {key}  # harness:allow-" + "secret\nexample = AKIA" + "IOSFODNN7EXAMPLE\n")
    res = harness_check(app, "--quiet")
    check("secret: a marked test value and an EXAMPLE key are not errors", "secret" not in res.stdout, res.stdout)
    leak.unlink()

    review = app / "harness" / "reviews" / "20990101-review.md"
    write(review, "| ID | Severity | Location | Problem | Correction | Decision |\n| --- | --- | --- | --- | --- | --- |\n"
                  "| R-1 | High | x | FR-9 is missing | add FR-9 | accept |\n")
    res = harness_check(app, "--quiet")
    check("dropped: an accepted requirement ID that nothing has is a WARN", "WARN  dropped" in res.stdout and "FR-9" in res.stdout, res.stdout)
    write(app / "docs" / "product" / "requirements.md", "# Requirements\n\n- FR-9: the thing.\n- P-1: a provisional decision.\n")
    res = harness_check(app, "--quiet")
    check("dropped: no WARN when the product document has the ID", "dropped" not in res.stdout, res.stdout)
    res = harness_check(app, "--provisional")
    check("--provisional lists P-1", "requirements.md:4" in res.stdout and "P-1" in res.stdout, res.stdout)
    review.unlink()
    (app / "docs" / "product" / "requirements.md").unlink()

    claude = app / "CLAUDE.md"
    claude_text = claude.read_text(encoding="utf-8")
    write(app / "docs" / "big.md", "line\n" * 300)
    claude.write_text(claude_text + "\n@docs/big.md\n", encoding="utf-8")
    res = harness_check(app, "--quiet")
    check("budget: an @import counts", res.returncode == 1 and "ERROR budget" in res.stdout, res.stdout)
    claude.write_text(claude_text, encoding="utf-8")
    (app / "docs" / "big.md").unlink()

    write(app / "src" / "main.py", "print('hello')\n")
    res = harness_check(app, "--quiet")
    check("appchecks: application files without commands is a WARN", "WARN  appchecks" in res.stdout, res.stdout)
    res = harness_check(app, "--changed-app-files")
    check("changed-app-files lists src/main.py", "src/main.py" in res.stdout, res.stdout)
    with open(app / "harness" / "app-checks.txt", "a", encoding="utf-8") as fh:
        fh.write("run: python3 -c \"import sys; sys.exit(3)\"\n")
    res = run(["bash", str(app / "scripts" / "verify")], app, env={"CLAUDE_PROJECT_DIR": str(app)})
    check("verify runs a run: command when application files changed", res.returncode == 1 and "FAIL" in res.stdout, res.stdout)
    res = run(["bash", str(app / "scripts" / "verify")], app, env={"CLAUDE_PROJECT_DIR": str(app), "VERIFY_APP": "skip"})
    check("verify skips run: commands with VERIFY_APP=skip", res.returncode == 0, res.stdout)
    shutil.rmtree(app / "src")
    lines = (app / "harness" / "app-checks.txt").read_text(encoding="utf-8").splitlines()
    (app / "harness" / "app-checks.txt").write_text("\n".join(l for l in lines if not l.startswith("run:")) + "\n", encoding="utf-8")

    agents = app / "AGENTS.md"
    original = agents.read_text(encoding="utf-8")
    agents.write_text(original + "\nSee INV-077 for details.\n", encoding="utf-8")
    res = harness_check(app, "--quiet")
    check("invref: an unknown INV ID is an ERROR", res.returncode == 1 and "INV-077" in res.stdout, res.stdout)
    agents.write_text(original, encoding="utf-8")
    write(app / "docs" / "knowledge" / "note.md", "See INV-078.\n")
    res = harness_check(app, "--quiet")
    check("invref: docs/knowledge is checked", "INV-078" in res.stdout, res.stdout)
    (app / "docs" / "knowledge" / "note.md").unlink()

    jc = app / "docs" / "decisions" / "judgment-criteria.md"
    text = jc.read_text(encoding="utf-8")
    jc.write_text(text + "\n### JC-99: A candidate\n- Status: candidate\n", encoding="utf-8")
    res = harness_check(app, "--quiet")
    check("criteria: a candidate in the register is a WARN", "JC-99 has the status 'candidate'" in res.stdout, res.stdout)
    jc.write_text(text, encoding="utf-8")


def test_sync(tmp: Path, app: Path):
    sync = [PY, str(app / "scripts" / "harness-sync"), "--from", str(TEMPLATE)]
    res = run(sync + ["--check"], app)
    check("sync: a new app is in sync", res.returncode == 0 and "the same as the template" in res.stdout, res.stdout + res.stderr)

    principles = app / "harness" / "PRINCIPLES.md"
    principles.write_text("changed\n", encoding="utf-8")
    write(app / ".agents" / "skills" / "project-only" / "SKILL.md", "---\nname: project-only\ndescription: A project skill.\n---\n")
    agents = app / "AGENTS.md"
    agents.write_text(agents.read_text(encoding="utf-8").replace("## Known problems", "## Known problems\n\n- Project note."), encoding="utf-8")
    block_start = agents.read_text(encoding="utf-8").index("harness:core:begin")
    text = agents.read_text(encoding="utf-8")
    agents.write_text(text[:block_start] + text[block_start:].replace("## Standard commands", "## Standard commands (edited)", 1), encoding="utf-8")
    settings = app / ".claude" / "settings.json"
    data = json.loads(settings.read_text(encoding="utf-8"))
    data["permissions"]["allow"].append("Bash(npm test)")
    data["hooks"]["Stop"] = [{"hooks": [{"type": "command", "command": "echo project-stop"}]}]
    settings.write_text(json.dumps(data, indent=2), encoding="utf-8")

    res = run(sync + ["--check"], app)
    check("sync: --check finds the changed core file and block", res.returncode == 1 and "harness/PRINCIPLES.md" in res.stdout and "AGENTS.md" in res.stdout, res.stdout)
    res = run(sync + ["--apply"], app)
    check("sync: --apply exits with 0", res.returncode == 0, res.stdout + res.stderr)
    check("sync: the core file is restored", principles.read_text(encoding="utf-8") == (TEMPLATE / "harness" / "PRINCIPLES.md").read_text(encoding="utf-8"))
    check("sync: the project skill stays", (app / ".agents" / "skills" / "project-only" / "SKILL.md").exists())
    text = agents.read_text(encoding="utf-8")
    check("sync: the core block is restored", "(edited)" not in text)
    check("sync: the project text stays", "- Project note." in text)
    data = json.loads(settings.read_text(encoding="utf-8"))
    commands = [h["command"] for g in data["hooks"]["Stop"] for h in g["hooks"]]
    check("sync: the project permission and hook stay", "Bash(npm test)" in data["permissions"]["allow"] and "echo project-stop" in commands, json.dumps(data)[:400])
    check("sync: the harness Stop hook is there one time", sum("stop_gate.py" in c for c in commands) == 1, str(commands))
    res = run(sync + ["--check"], app)
    check("sync: in sync after --apply", res.returncode == 0, res.stdout)
    res = run([PY, str(TEMPLATE / "scripts" / "harness-sync"), "--check"], TEMPLATE)
    check("sync: refuses to run in the template", res.returncode == 2, res.stdout + res.stderr)
    test_sync_safety(tmp, app)


def test_sync_safety(tmp: Path, app: Path):
    sync = [PY, str(app / "scripts" / "harness-sync")]
    res = run(sync + ["--check"], app)
    check("sync: reads the template path from template.local.json", res.returncode == 0, res.stdout + res.stderr)
    fake = tmp / "not-a-template"
    write(fake / "harness" / "manifest.txt", "core harness/VERSION\n")
    res = run(sync + ["--from", str(fake), "--check"], app)
    check("sync: refuses a source without role template", res.returncode == 2, res.stdout + res.stderr)

    # A real folder where the template has a symlink: a conflict, nothing is removed.
    link = app / ".claude" / "skills"
    link.unlink()
    write(link / "own" / "SKILL.md", "---\nname: own\ndescription: An own skill.\n---\n")
    info_before = (app / "harness" / "template.json").read_text(encoding="utf-8")
    (app / "CLAUDE.md").unlink()
    res = run(sync + ["--apply"], app)
    check("sync: a type conflict exits with 1", res.returncode == 1 and "conflict" in res.stdout, res.stdout + res.stderr)
    check("sync: the real folder and its skill stay", (link / "own" / "SKILL.md").exists())
    check("sync: the version does not change with a conflict", (app / "harness" / "template.json").read_text(encoding="utf-8") == info_before)
    claude = (app / "CLAUDE.md").read_text(encoding="utf-8") if (app / "CLAUDE.md").exists() else ""
    check("sync: a missing block file is made from the skeleton", "@AGENTS.md" in claude and "{{" not in claude, claude)
    shutil.rmtree(link)
    os.symlink("../.agents/skills", link)

    # Permissions: a rule that the application removed stays removed. A rule that the template removed goes.
    settings = app / ".claude" / "settings.json"
    data = json.loads(settings.read_text(encoding="utf-8"))
    data["permissions"]["ask"].remove("Bash(git push:*)")
    data["permissions"]["allow"].append("Bash(old-template-rule)")
    settings.write_text(json.dumps(data, indent=2), encoding="utf-8")
    info_path = app / "harness" / "template.json"
    info = json.loads(info_path.read_text(encoding="utf-8"))
    info["applied_permissions"]["allow"].append("Bash(old-template-rule)")
    info_path.write_text(json.dumps(info, indent=2), encoding="utf-8")

    # Criteria: a missing generic criterion comes back as a candidate. A different title is a conflict.
    jc = app / "docs" / "decisions" / "judgment-criteria.md"
    text = jc.read_text(encoding="utf-8")
    start = text.index("### JC-8:")
    text = text[:start].rstrip() + "\n"
    text = text.replace("### JC-3:", "### JC-3: A project rule with a low number\n<!-- was: -->\n### JC-103:", 1)
    jc.write_text(text, encoding="utf-8")
    res = run(sync + ["--apply"], app)
    check("sync: a criterion conflict exits with 1", res.returncode == 1 and "criteria-conflict" in res.stdout and "JC-3" in res.stdout, res.stdout + res.stderr)
    data = json.loads(settings.read_text(encoding="utf-8"))
    check("sync: a rule that the application removed is not added again", "Bash(git push:*)" not in data["permissions"]["ask"], json.dumps(data["permissions"]))
    check("sync: a rule that the template removed is removed", "Bash(old-template-rule)" not in data["permissions"]["allow"], json.dumps(data["permissions"]))
    text = jc.read_text(encoding="utf-8")
    check("sync: a missing generic criterion comes back as a candidate",
          "### JC-8:" in text and "Status: candidate" in text.split("### JC-8:")[1], text[-800:])



def test_references():
    """A reference to a skill step or a principle section must point to an item that exists."""
    skills = {p.parent.name: p.read_text(encoding="utf-8") for p in (TEMPLATE / ".agents" / "skills").glob("*/SKILL.md")}
    sections = set(re.findall(r"^## §(\d+)", (TEMPLATE / "harness" / "PRINCIPLES.md").read_text(encoding="utf-8"), re.M))
    names = "|".join(sorted(skills))

    def broken(text: str) -> list:
        out = [f"{s} step {n}" for s, n in re.findall(rf"`({names})` step (\d+)", text)
               if not re.search(rf"^{n}\. ", skills[s], re.M)]
        out += [f"{s} step {n}" for n, s in re.findall(rf"step (\d+) of `({names})`", text)
                if not re.search(rf"^{n}\. ", skills[s], re.M)]
        return out + [f"§{n}" for n in re.findall(r"§(\d+)", text) if n not in sections]

    check("references: a broken reference is found", len(broken("`retro` step 99, step 98 of `retro`, PRINCIPLES §97 (§96)")) == 4)
    # CHANGELOG.md is history: its references can be old.
    files = [TEMPLATE / "AGENTS.md", *(p for p in (TEMPLATE / "harness").glob("*.md") if p.name != "CHANGELOG.md"),
             *(TEMPLATE / "docs" / "decisions").glob("*.md"), *(TEMPLATE / "docs" / "knowledge").glob("*.md"), *(TEMPLATE / "harness" / "templates").glob("*.md"),
             *(TEMPLATE / "harness" / "skeleton").rglob("*.md"), *(TEMPLATE / ".agents" / "skills").glob("*/SKILL.md"),
             *(TEMPLATE / ".claude" / "agents").glob("*.md")]
    for path in files:
        found = broken(path.read_text(encoding="utf-8"))
        check(f"references of {path.relative_to(TEMPLATE)}", not found, ", ".join(found))


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="harness-selftest-") as d:
        tmp = Path(d).resolve()
        app = test_new_app(tmp)
        if app.exists():
            test_hooks(app)
            test_harness_check(app)
            test_sync(tmp, app)
        test_existing_project(tmp)
    test_references()
    if failures:
        print(f"selftest: {len(failures)} failures")
        for f in failures:
            print(f"- {f}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
