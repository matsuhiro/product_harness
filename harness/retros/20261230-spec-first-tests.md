# Retrospective: 20261230-spec-first-tests

- Date: 2026-12-30
- Work item: [../work/20261230-spec-first-tests.md](../work/20261230-spec-first-tests.md)
- Kind and size: harness, normal
- The owner's feedback: accepted. The owner approved the merge and asked for this retrospective (2026-12-30).

## What occurred

| Type | Description | Evidence |
| --- | --- | --- |
| Correction from the owner | None | The conversation |
| Verification failure or rework | The first local commit had the name and details of the private source application in four files and in its message. I found it before the push and replaced the commit. Nothing private went to GitHub. | `gh repo view` (this repository is public, the application is private). A search of the pushed diff and the pull request text for the name |
| Information that was not available | The effect of the new texts on the behavior of an agent. Not measured. | Work item "Evidence" |
| Knowledge that did not help or was wrong | One proposal named a "Commits" section in the core block. The template does not have that section. | Work item P-1 |
| Rule, step, or record of the harness that cost work for nothing | `harness-sync`, "Take in upstream proposals", step 4 tells the agent to name the source application in the changelog. In a public repository this puts a private name outside. | `.agents/skills/harness-sync/SKILL.md` |
| Method that gave good results | (1) A read of the retrospective of 2026-12-08 before the push showed the earlier leak. (2) A dry run of the sync into the source application showed local corrections that a sync removes. | `harness/retros/20261208-harness-build.md`, `scripts/harness-sync --diff` |

## KPT

- Keep: a dry run of the sync into the source application before the owner decides.
- Problem: the check of the visibility came after the commit, not before the text was written. I also did not read the "Revisit when" conditions of the deferred issues at the start, so I found late that version 1.2.0 meets the condition of D-6.
- Try: check the visibility of both repositories in the first step of taking in a proposal.
- Learning: a harness step can cause a leak when an agent follows it correctly.
- Decision: none.

## Root causes

| Problem or correction | Why the first decision was not correct | Cause type | Mechanism that prevents it |
| --- | --- | --- | --- |
| The name of a private application was in the local commit | Step 4 of the skill asks for the name, and no step asks if the name can be public. The leak of 2026-12-08 gave no change in this skill. | G | L-6: correct the step |
| A proposal changed a section that the template does not have | The proposal came from the application's copy of the core block, which had a local change | B | Step 2 of the skill compares each proposal with the current rules. It worked here. |
| D-6 was found late | `work-start` asks for the "Revisit when" conditions, and I did not read them | B | None new. One event. D-6 is now `revisit`. |

## Judgment criteria candidates

- None. JC-11 came from the proposal, and the owner already adopted it.

## Learning candidates

- L-6 (Type: skill): do not name a private source application in the records of the template. Accepted on 2026-12-30, version 1.2.1.

## One-time items

- The pull request of the first commit was not affected: the commit with the name was never pushed.
