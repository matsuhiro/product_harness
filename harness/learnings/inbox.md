# Learning candidates (not decided)

The format and the rules are in [../REGISTERS.md](../REGISTERS.md) ("Learning candidates"). The owner accepts, changes, or rejects each candidate.

## Candidates

### L-6: Do not name a private source application in the records of the template
- Added: 2026-12-30
- Evidence: `20261230-spec-first-tests`: the first local commit named a private application, because the skill step asks for the name. `20261208-harness-build`: the first push put the name of a private project into this public repository.
- Type: skill
- Scope: generic
- Proposed location and enforcement level: `.agents/skills/harness-sync/SKILL.md`, "Take in upstream proposals", level 1 (version 1.2.1). Step 1: check with `gh repo view` if this repository is public and if the source application is private. Step 4: the changelog row names the proposal by its date. It names the source application only if that application is public or this repository is private.
- Overlap or disagreement with current items: L-3 (a local list of private words) was rejected on 2026-12-08. This candidate adds no check. It corrects the step that asks for the name.
