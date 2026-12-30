---
id: 20261230-spec-first-tests
title: Take in two upstream proposals about tests that come from the specification
kind: harness
status: done
size: normal
---

# Take in two upstream proposals about tests that come from the specification

## Work definition

- Goal: the template has the changes of two upstream proposals of a private application, from 2026-12-29 and 2026-12-30 (owner request, 2026-12-30: "2通ともひな形に採用して").
- Non-goals: other upstream proposals. A sync into an application. A mechanism that checks these rules.
- Acceptance criteria (each one testable):
  - [x] AC-1: the diff has the three changes of the first proposal in `AGENTS.md` (core block), `build-slice` step 4, and `reviewer.md` step 3.
  - [x] AC-2: JC-11 is `adopted` and `generic`, and it has the exception for the commit that fails.
  - [x] AC-3: an application that `scripts/new-app` makes from this version has all four texts.
  - [x] AC-4: `VERIFY_APP=all scripts/verify` exits with 0, and `harness/VERSION` is 1.2.0 with rows in `harness/CHANGELOG.md`.
- Verification: `VERIFY_APP=all scripts/verify` and `scripts/new-app` into a scratch folder.
- Points where human approval is necessary: `git push` and the pull request (INV-008).
- Knowledge that we read: `docs/knowledge/template-architecture.md`, `docs/product/brief.md`, `harness-sync` skill ("Take in upstream proposals").
- Criteria that we applied:
  - JC-1: the rule about the commit is in JC-11 only. `build-slice` refers to it.
  - JC-4: the visibility of the source application comes from GitHub, not from a guess.

## Progress

- 2026-12-30: the changes are written and verified. The owner approved the commit, the push, and the pull request ("コミットしてpushし、PRを作成して").
- 2026-12-30: pull request #4 is merged after CI passed (`c2578af`). CI on `main` also passed.

## Decisions

| Decision | Reason | Decided by |
| --- | --- | --- |
| Take in both proposals | The owner's request | human:matsuhiro, 2026-12-30 |
| P-1: the exception for the failing commit is in JC-11, not in `AGENTS.md` | The second proposal names a "Commits" section in the core block. Only the source application has that section. The template has no rule that each commit passes, so an exception there has no rule to change | AI, provisional |
| P-2: version 1.2.0 | New items, and no work is necessary in an application (`harness-sync` skill, step 4) | AI, provisional |
| P-3: the background of JC-11 names only arXiv:2607.05139 | The proposals read the two other sources only as a search summary | AI, provisional |
| P-4: no independent review | The change is text only and not `large` (PRINCIPLES §8) | AI, provisional |

## Evidence

- AC-1 and AC-2: `git diff` shows the three texts and JC-11.
- AC-3: `scripts/new-app` into a scratch folder exits with 0. `grep` finds the texts in `AGENTS.md`, `build-slice/SKILL.md`, `reviewer.md`, and JC-11 with `Status: adopted`. `scripts/harness-check --summary` there shows "OK".
- AC-4: `VERIFY_APP=all scripts/verify` exits with 0. `scripts/harness-check --summary` shows "OK".
- Not verified: the effect of the new texts on the behavior of an agent.

## Problems of the environment or the harness

- `scripts/harness-sync` replaces a core block, so local text that an application put in it is lost. The application must propose the text upstream before the sync. `--diff` shows the loss.
- The `harness-sync` skill (step 4 of "Take in upstream proposals") tells the agent to name the source application in `harness/CHANGELOG.md`. This repository is public, and the source application is private. The records here do not name it.

## Demo

| Criterion | Status |
| --- | --- |
| AC-1 the three changes of the first proposal | Met |
| AC-2 JC-11 with the exception | Met |
| AC-3 a new application gets all four texts | Met: `scripts/new-app` into a scratch folder |
| AC-4 checks and version | Met: exit 0, version 1.2.0 |

## Feedback

- 2026-12-30, human:matsuhiro: "合格したらマージ", then "振り返りと提案2通の状態更新を進めて" as the answer to the question if the result is accepted.
