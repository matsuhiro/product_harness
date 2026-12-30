---
id: 20261230-hooks-and-commits
title: Take in upstream proposals for the hooks, the deletion guard, and the commits
kind: harness
status: done
size: normal
---

# Take in upstream proposals for the hooks, the deletion guard, and the commits

## Work definition

- Goal: the template has four corrections of a private application, so that a sync does not remove them there (owner request, 2026-12-30: "4点をひな形に採用する作業を進めて"). They are: the hooks in a worktree, two corrections of the deletion pattern, and the "Commits" section.
- Non-goals: a sync into an application. Other upstream proposals. A change of `.claude/settings.json`.
- Acceptance criteria (each one testable):
  - [x] AC-1: if `cwd` is in a linked worktree of the same repository that has a guard pattern, the five hooks examine it. In all other cases they use the project folder.
  - [x] AC-2: in a worktree, the Stop and SessionStart hooks make `scripts/verify` and `scripts/harness-check` examine the worktree.
  - [x] AC-3: the deletion patterns refuse the root and home folder with quotes, `\`, `/`, and `*` around it, and before `)`, a backquote, `>`, or `<`. They permit safe commands on different lines. They refuse each command on one line that version 1.2.1 refused.
  - [x] AC-4: `tests/test_hooks.py` fails with the hooks and the pattern of version 1.2.1 and is successful with the new ones.
  - [x] AC-5: `AGENTS.md` has the "Commits" section in the core block, with JC-11 as the one exception.
  - [x] AC-6: version 1.3.0, the changelog, and the illustrated guide (D-6) agree with the code. `VERIFY_APP=all scripts/verify` exits with 0.
- Verification: `VERIFY_APP=all scripts/verify`, `scripts/new-app` into a scratch folder, one independent review (PRINCIPLES §8: hooks).
- Points where human approval is necessary: the change of `harness/hooks/` (INV-008), `git push`, the pull request.
- Knowledge that we read: `docs/knowledge/template-architecture.md`, `docs/decisions/deferred-issues.md` (D-6: its condition occurs), `harness-sync` skill.
- Criteria that we applied:
  - JC-1: the exception for a commit that fails is in JC-11. The "Commits" section refers to it.
  - JC-11: the tests are in their own commit before the hooks.

## Progress

- 2026-12-30: draft made and tested in a scratch clone, one independent review done, findings corrected.
- 2026-12-30: the owner read the difference and approved it. The change is on the branch `claude/hooks-and-commits`, the tests first. No push.

## Decisions

| Decision | Reason | Decided by |
| --- | --- | --- |
| Take in the four corrections | The owner's request | human:matsuhiro, 2026-12-30 |
| Apply the change of `harness/hooks/` and the other files as shown | "反映する 試験を先に、次にフックと文書をコミットします。pushはしません。" (INV-008) | human:matsuhiro, 2026-12-30 |
| P-1: the Stop and SessionStart hooks give the worktree to their commands in `CLAUDE_PROJECT_DIR` | The proposal did not have this. `scripts/harness-check` reads this variable first, so it examined the main checkout and showed no error of the worktree | AI, provisional |
| P-2: a worktree without a guard pattern uses the patterns of the project folder. A worktree with patterns uses only its own | The proposal wants a corrected pattern in a worktree to have an effect. An empty file must not remove the protection (review) | AI, provisional |
| P-3: a second deletion pattern for quoted arguments | The new pattern stops at a line break. The review found that a line break in a quoted argument hid a dangerous command | AI, provisional |
| P-4: the "Commits" section says that a commit on a work branch needs no approval | The text of the application was an approval of one owner. The template is for each owner (review) | AI, provisional |
| P-5: version 1.3.0 | New items and stronger rules, and no work is necessary in an application | AI, provisional |

## Evidence

- AC-1, AC-2, AC-3: `tests/test_hooks.py`, 12 tests, successful.
- AC-3, commands on one line: 10 million random commands, compared with the pattern of version 1.2.1. The new patterns refuse each command that the old pattern refused.
- AC-4: in the commit that has only the tests, the 12 tests give 28 failures. In the next commit they are successful.
- AC-5: `AGENTS.md` "Commits". An application from `scripts/new-app` has the section and the same hooks, and its `scripts/harness-check` is OK.
- AC-6: `VERIFY_APP=all scripts/verify` exits with 0 in each commit after the first one. The changed sections of the guide were examined at a width of 1280 and 500 pixels.
- Goal: `scripts/harness-sync --check` and `--diff` in the source application (read only) remove none of its four corrections.
- Independent review, one round, no High finding. Corrected: a line break in a quoted argument (Medium), a worktree with an empty pattern file (Medium), two safeguards without a test (Medium), `GIT_*` variables in the Stop hook, `--path-format` (needs git 2.31), the approval text, the missing records (Low).
- Not corrected (Low): the deletion patterns need several seconds for one line with thousands of `rm` words. The guard has 10 seconds. No real command has this shape.
- Not verified: the tests on Linux (CI does this after a push), and the `cwd` that Claude Code sends in each situation. The corrections after the review did not get a second review.
- Known limit: a dangerous command is not refused if a line break is in a `$(...)` without quotes.

## Problems of the environment or the harness

- The guard of the source application refused two shell commands that only wrote example text for the tests. The text went into a file with the Write tool. No deletion ran.

## Demo

2026-12-30, in the conversation: the four corrections, the evidence for each criterion, the limits, and the items that are not verified.

## Feedback

- 2026-12-30, human:matsuhiro: "マージする", then "振り返りを進める 訂正なしとして振り返りを書き、候補をお見せします。" as the answer to the question for feedback. No correction.
- CI on Linux was successful, on the pull request and on `main` (`a3d18e5`).
- Retrospective: [20261230-hooks-and-commits](../retros/20261230-hooks-and-commits.md)
