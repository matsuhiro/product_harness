---
id: 20261230-guard-quote-start
title: Do not refuse safe commands after a quoted recursive deletion
kind: fix
status: done
size: small
---

# Do not refuse safe commands after a quoted recursive deletion

## Work definition

- Goal: the second deletion pattern of version 1.3.0 does not refuse safe commands on different lines.
- Non-goals: the unquoted `$(...)` with a line break (known limit of 1.3.0). The speed for thousands of `rm` words on one line.
- Acceptance criteria (each one testable):
  - [x] AC-1: the guard permits safe commands on the lines after a recursive deletion in a quoted string (`tests/test_hooks.py`, `test_deletion_patterns`).
  - [x] AC-2: the guard refuses each earlier example of the test, and each command that the unchanged first pattern refuses.
  - [x] AC-3: a line break or `;` in a quoted argument does not hide a dangerous command.
  - [x] AC-4: version 1.3.1. `VERIFY_APP=all scripts/verify` exits with 0.
- Verification: `tests/test_hooks.py`, a comparison with random and real commands, one independent review (PRINCIPLES §8).
- Points where human approval is necessary: `git push`, the pull request, the merge.
- Criteria that we applied: JC-11 (the tests are in their own commit first).

## Decisions

| Decision | Reason | Decided by |
| --- | --- | --- |
| Correct the template before the sync into the application | The application does not get the defect, and one sync is sufficient | human:matsuhiro, 2026-12-30: "先に直す" |
| A quote starts an argument only after a space or `=`, and `"$(...)"` can contain quotes with one level of brackets inside | The review proposed a pattern of 1,124 characters. This one has 417 and refuses the same four examples. A quote directly after a different character usually ends a string. The first pattern still examines each line | AI, provisional |

## Evidence

- The first commit has only tests: 5 examples fail. The second one has the examples of the review: 4 fail with the first correction. With the final pattern, all 12 tests are successful.
- 4 million random commands, with line breaks: the final patterns refuse each command that the first pattern refuses.
- 177 commands of a real session (17 with `rm`): the same 2 refusals with the first pattern, version 1.3.0, and version 1.3.1.
- Speed: 0.001 seconds for the slowest real command. One line with 2,000 deletion words needs 3 to 4 seconds (version 1.3.0: 2 to 3 seconds). The hook has 10 seconds.
- Independent review, one round, no High finding. Corrected (Medium): quotes in `"$(...)"` hid a dangerous command that version 1.3.0 refused. The four examples are in the test. The correction after the review did not get a second review, because it has a test (PRINCIPLES §8).
- Accepted limits (Low): a quote that starts in the middle of a word and contains a separator hides a dangerous command (version 1.3.0 refused it). A safe command with a space before the closing quote can still be refused.
- The first pattern of the file is from version 1.3.0. "Each command that the first pattern refuses" is not the same as each command that version 1.2.1 refused: the unquoted line break is the known limit.

## Problems of the environment or the harness

- The comparison of version 1.3.0 used only commands on one line, so it did not find this defect.

## Demo

2026-12-30, in the conversation: the defect with an example, the correction, and the results of the comparison, before the owner decided.

## Feedback

- 2026-12-30, human:matsuhiro: "先に直す", then "やり取りが長いな。最後まで完走してmainを最新にしてアーカイブできる状態まで持っていってほしい。" The owner told the agent to finish the push, the merge, and the records without more questions. There was no separate feedback on the final result.
- Retrospective: [20261230-guard-quote-start](../retros/20261230-guard-quote-start.md)
