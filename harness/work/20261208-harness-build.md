---
id: 20261208-harness-build
title: Build the generic application harness from an earlier harness of the owner
kind: harness
status: done
size: large
---

# Build the generic application harness from an earlier harness of the owner

## Work definition

- Goal: Read the harness of an earlier project of the owner (private), extract its knowledge and know-how, and build a generic harness for the creation of applications in this repository (owner request, 2026-12-08).
- Non-goals: An application. Changes to the earlier project. A push or a publication.
- Acceptance criteria (3 to 7, each one testable):
  - [x] AC1: `scripts/new-app <folder>` makes an application repository whose `scripts/harness-check` has no ERROR and whose `scripts/verify` exits with 0 (`tests/selftest.py`, `test_new_app`).
  - [x] AC2: Each hook blocks or records its condition and passes the negative case: guard, fast check, correction capture, Stop gate, SessionStart (`tests/selftest.py`, `test_hooks`).
  - [x] AC3: `scripts/harness-check` finds a done item without feedback, an unchecked criterion, slice work before approvals, an approval without a human actor, a secret, an unknown INV ID, a candidate in the criteria register, and application files without commands (`tests/selftest.py`, `test_harness_check`).
  - [x] AC4: `scripts/harness-sync` restores core files and core blocks, keeps project files, project text, project permissions, and project hooks, and refuses to run in the template. It never removes a folder, keeps a permission rule that the application removed, and reports conflicts (`tests/selftest.py`, `test_sync`, `test_sync_safety`).
  - [x] AC5: The template itself passes `scripts/verify` and `scripts/harness-check` without ERROR, and the always-loaded files are 200 lines or less.
  - [x] AC6: An origin record lists each mechanism of the earlier harness as kept, changed, removed, or new, with the reason (PRINCIPLES §13). The owner removed the record on 2026-12-08, because the source is private.
  - [x] AC7: A reviewer in a different context examines the criteria and the files, and each finding is corrected or has a reason (`verify` step 9).
- Verification: `scripts/verify` (runs `tests/selftest.py`), `scripts/harness-check`, the `reviewer` subagent.
- Points where human approval is necessary: none during the build (no push, no publication). The owner approves the brief and the provisional decisions in the demonstration.
- Knowledge that we read: the harness of the earlier project, a code-review proposal. The harness-builder skill (blueprint, OKF format, template harness-check).
- Criteria that we applied: JC-1 (one rule in one place: `REGISTERS.md`, core blocks, `hduplicate`), JC-2 (`run:` commands only when application files changed), JC-5 (each periodic process has a check: gardening, inbox, deferred), JC-6 (record gaps are WARN), JC-7 (three critical questions at the start, each with options and a recommendation, by the owner's request).

## Progress

- Read the earlier harness and the harness-builder skill.
- Asked the owner three critical questions. The owner selected the recommended option for each (VC-1, VC-2, VC-3).
- Wrote the core documents, 15 skills, 11 templates, 5 hooks, 5 scripts, the skeleton, the registers, and the self-test.
- The self-test found 4 real defects in the first run (INV IDs in headings, links to a brief that does not exist yet, duplicate rule sentences). Corrected.
- An independent reviewer (general-purpose subagent with the instructions of `.claude/agents/reviewer.md`, fresh context) examined AC1 to AC7 and all files. Result: AC1, AC2, AC3, AC5 pass. AC4 and AC6 fail. 2 High, 9 Medium, 12 Low findings.
- Corrected all 23 findings (table in "Evidence"). Added self-test checks for them. No second review round: the corrections have tests and a mutation run.

## Decisions

| Decision | Reason | Decided by |
| --- | --- | --- |
| Template with a generator, learnings flow back | Owner answer 1 | human:matsuhiro (VC-1) |
| Own light lifecycle, no AI-DLC | Owner answer 2 | human:matsuhiro (VC-2) |
| English (STE style) files, Japanese messages | Owner answer 3 | human:matsuhiro (VC-3) |
| Knowledge format OKF v0.2 instead of an older metadata format | Current format of the harness-builder skill. The template parser of harness-builder was reused. | AI (P-1) |
| Hooks stay in `harness/hooks/` with a shared `_lib.py` | Tool-neutral place, less duplicate code than the earlier harness | AI (P-2) |
| `git push` is in permission `ask` by default | The default is the safe side (INV-008). | AI (P-3) |
| The owner id `matsuhiro` (from the earlier project) | The same owner. The owner confirmed it in the retrospective. | AI (P-4), confirmed by human:matsuhiro, 2026-12-08 |
| `git init` in this folder, no commit | The Stop gate and the secret check need git. A commit needs the owner. | AI (P-5) |
| The version stays 1.0.0 after the review corrections | No application uses the template yet. The corrections are part of the first version. | AI (P-6) |
| JC-7 keeps the original text. The start-of-task exception is candidate L-1 | Only the owner changes a criterion (INV-007). | AI (P-7) |

### DEC-1: The four kinds of files and the core blocks
- Background: A template must update applications later without loss of their own text. `AGENTS.md` and `INVARIANTS.md` have both generic and project text.
- Options: (a) copy everything once, no sync; (b) core files only, project text in other files; (c) core files plus marked core blocks in mixed files, plus a JSON merge for the settings.
- Selected: (c).
- Reason: (a) loses all later improvements. (b) forces a second always-loaded file for project text, and Codex does not read imports.
- Not selected: (a), (b) for the reasons above.
- Criteria used: JC-1, VC-1.
- Certainty: The self-test shows the sync in both directions. Not known: how often applications edit core files by mistake.
- Reusable criterion candidate: none.

### DEC-2: The lifecycle gate is the work cycle, not a new mechanism
- Background: VC-2 needs an own lifecycle.
- Options: (a) a state machine with its own gate files and hooks; (b) each phase is a work item, and its gate is the owner's feedback on the demo (INV-006), with the approval in the artifact frontmatter.
- Selected: (b).
- Reason: One mechanism, already enforced. Two systems need many exceptions.
- Not selected: (a): more state, more hooks, more rules about ownership.
- Criteria used: VC-2, PRINCIPLES §1.
- Certainty: The checks work (self-test). Not proven on a real application (D-1 in `docs/decisions/deferred-issues.md`).
- Reusable criterion candidate: none.

### DEC-3: The sync reports conflicts and asks the owner; it does not decide
- Background: The reviewer showed data loss: `--apply` removed a real `.claude/skills/` folder, the CI setup steps of an application, and permission rules that the owner removed.
- Options: (a) a `--force` flag that keeps the old behavior; (b) report `conflict`, write the other changes, keep the old version until the owner merges by hand.
- Selected: (b). The CI workflow moved from core to the skeleton. `CLAUDE.md` became a block file. Permission rules follow `applied_permissions`. New generic criteria come as candidates.
- Reason: An application must never lose its own work in a sync (VC-1: learnings flow in both directions).
- Not selected: (a): one wrong flag loses data.
- Criteria used: VC-1, INV-007, PRINCIPLES §3.
- Certainty: `test_sync_safety` and a mutation run (6 failures when the old code comes back).
- Reusable criterion candidate: none.

## Evidence

- `python3 tests/selftest.py`: exit 0, 99 checks, 3.6 s.
- Mutation run on a copy (old sync copy, old permission merge, no criteria sync, old Feedback rule, no `dropped`): 6 failures. The new tests can fail.
- `scripts/verify`: exit 0.
- `scripts/harness-check`: 0 errors, 0 warnings, 70 always-loaded lines (budget 200), 1 learning candidate (L-1).
- `scripts/new-app <scratch>/todo-app --name todo-app --owner matsuhiro`: 76 files, `harness-check: OK`. In it, `scripts/harness-sync --check`: "the same as the template", exit 0.
- Reviewer (AC7): the findings and their corrections:

| ID | Finding | Correction |
| --- | --- | --- |
| H1 | sync removed a real folder and replaced `CLAUDE.md` | `conflict` for a type mismatch. `CLAUDE.md` is a block file. |
| H2 | sync replaced the CI setup of the application | The workflow is in the skeleton, not in the core. |
| M1 | sync added removed permission rules again | `applied_permissions` in `harness/template.json` |
| M2 | prototype approvals: LIFECYCLE and the check disagree | LIFECYCLE says `brief.md`, `plan.md` |
| M3 | slice progress reset the plan to draft | Progress columns and Promises keep the status |
| M4 | done without a Feedback section passed | ERROR |
| M5 | git-ignored Markdown checked; no secret allowlist | `md_files` from git; `EXAMPLE` and `harness:allow-secret` |
| M6 | JC-7 changed by the AI | Back to the original text; L-1 in the inbox |
| M7 | origin table incomplete; checks of the earlier harness lost | `dropped`, `--provisional`, `@import` budget, rows added, verify step 8, `.gitattributes`, gardening items |
| M8 | criteria numbers of template and application can collide | JC-1 to JC-99 generic, JC-101 and higher project; sync adds candidates and reports conflicts |
| M9 | `lifecycle_override` not named | INV-009, `work-start`, work template |
| L1 | guard patterns easy to avoid | Wider patterns, 12 cases in the self-test |
| L2 | new-app in a parent of the template | Refused |
| L3 | sync from any folder | Source needs role `template` |
| L4 | version changed with open conflicts | Version stays, exit 1 |
| L5 | missing block file copied with template text | Made from the skeleton |
| L6 | "no size means normal" disagreed with the check | Removed |
| L7 | all of `scripts/` counted as harness | Only the harness script names |
| L8 | invref did not read product and knowledge | It reads them |
| L9 | `human:` with no id passed | `^human:\S+` |
| L10 | no git: no verify in the Stop gate, no changed files | Verify runs; all application files count |
| L11 | absolute template path in git | `harness/template.local.json`, git-ignored |
| L12 | `ask` rules do not cover Bash | Written in INV-008 |

## Demo

- 2026-12-08: demonstration to the owner in Japanese (goal, result, verification, open items, decisions P-1 to P-7, DEC-1 to DEC-3, questions about the brief, the owner id, and L-1).

## Feedback

- 2026-12-08, human:matsuhiro: "commit and push" to `github.com/matsuhiro/product_harness` (public). Pushed `47cbc91`.
- 2026-12-08, human:matsuhiro: the source project is private. Remove all its information from this repository (the origin record, the name, the details). Do not let anything about what it is go outside. Done: 14 files, one new commit `0078dfc`. The owner replaced `47cbc91` with a force push. The old commit stays reachable on GitHub by its SHA. The owner accepted this: "not so confidential".
- 2026-12-08, human:matsuhiro: "OK" to the demonstration (goal, result, verification, open items, decisions). The questions about the brief, the owner id, and L-1 are asked one at a time in `retro`.

## Handoff

- Current state: done. Retrospective: `harness/retros/20261208-harness-build.md`.
- Not complete: the decisions on D-2 to D-4 (candidates in `docs/decisions/deferred-issues.md`). The brief is approved, the owner id is confirmed, JC-8 and JC-9 are adopted, L-3 is rejected.
- Known problems: see `docs/decisions/deferred-issues.md` (D-1 to D-4).
- Next step: decide D-2 to D-4 (at the first gardening at the latest). Start the first application with `scripts/new-app`.
