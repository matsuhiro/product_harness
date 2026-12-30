# Retrospective: 20261230-hooks-and-commits

- Date: 2026-12-30
- Work item: [../work/20261230-hooks-and-commits.md](../work/20261230-hooks-and-commits.md)
- Kind and size: harness, normal
- The owner's feedback: accepted with no correction (2026-12-30).

## What occurred

| Type | Description | Evidence |
| --- | --- | --- |
| Correction from the owner | None | The conversation |
| Verification failure or rework | The corrections that the application had already accepted still had three gaps: `scripts/harness-check` examined the main checkout, a line break in a quoted argument hid a dangerous command, and an empty pattern file removed the protection. I found the first one. The independent review found the other two. All three were corrected before the owner read the difference. | Work item P-1 to P-3, "Evidence" |
| Information that was not available | The `cwd` that Claude Code sends in each situation. Not verified. | Work item "Evidence" |
| Knowledge that did not help or was wrong | (1) The "Commits" section had no proposal file: the application changed a core block without one. (2) I told the owner "24 failures" for the old hooks. That count was from before the last tests. The correct count is 28, and the records have it. | The message with the difference, commit `210e907` |
| Rule, step, or record of the harness that cost work for nothing | The guard refused two shell commands that only wrote example text for the tests. | Work item "Problems of the environment or the harness" |
| Method that gave good results | (1) The complete change was made, tested, and reviewed in a scratch clone before the question for approval (INV-008). The commits were then compared with the approved difference: no difference. (2) The first use of JC-11: the commit with only the tests failed, and the next one was successful. (3) The new patterns were compared with the old ones on random commands. | Work item, commits `210e907` and `4492053` |

## KPT

- Keep: show the owner a change of the hooks only after its tests and its review.
- Problem: a count in the message to the owner was older than the tests.
- Try: count again in the message that asks for a decision.
- Learning: a change that an application accepted is not proof that the change is complete. The review of PRINCIPLES §8 is also useful for a change that comes from an application.
- Decision: JC-12 (from L-7).

## Root causes

| Problem or correction | Why the first decision was not correct | Cause type | Mechanism that prevents it |
| --- | --- | --- | --- |
| Three gaps in accepted corrections | The tests of the application had no case for them | E | The review of PRINCIPLES §8 found two. `tests/test_hooks.py` now has a test for each one. |
| No proposal file for "Commits" | The application made a local change in a core block and did not write a proposal | B | `harness-sync`, "Pull a template update", step 3 finds it before a sync. It worked here. None new. |
| An old count in a message | I did not run the old hooks again after I added tests | B | `verify` already says that an earlier result is evidence only if nothing changed after it. One event. None new. |
| The guard refused example text | The guard examines the text of a command, not its effect | F | None. This is a known limit in the illustrated guide. A weaker guard is a larger risk. |

## Judgment criteria candidates

- L-7 (Type: criterion, action: add): make and test a protected change in a scratch copy before the question for approval. Accepted on 2026-12-30: JC-12.

## Learning candidates

- None. The rules that exist cover the other problems.

## One-time items

- `gh pr create` and `gh pr merge` needed one identical repeat, because the client asked for it.
