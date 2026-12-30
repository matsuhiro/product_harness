# product_harness

product_harness is a template of a harness for AI agents that build applications. `scripts/new-app` copies the harness into a new application repository. Each application improves its own harness through retrospectives and sends generic learnings back here as upstream proposals. This repository also uses the harness for its own work.

- Owner: `human:matsuhiro`. Write all messages to the owner (questions, reports, demonstrations) in Japanese.
- The core value and the AI discretion: [docs/product/brief.md](docs/product/brief.md).
- The structure of the template (core files, core blocks, skeleton, sync): [docs/knowledge/template-architecture.md](docs/knowledge/template-architecture.md).

## Project commands

- Make an application: `scripts/new-app <folder> --name <name> --owner <id>`.
- Tests of the template: `python3 tests/selftest.py` and `python3 tests/test_hooks.py` (`scripts/verify` runs them, `harness/app-checks.txt`).
- A change to a core file (`harness/manifest.txt`) increases `harness/VERSION` and adds a row to `harness/CHANGELOG.md` (`harness-sync` skill, "Take in upstream proposals").
- Text in `harness/skeleton/` becomes the first version of an application file. Keep it short and generic.

<!-- harness:core:begin -->
## How to work

Write code, commands, and identifiers as they are. Write messages to the owner in the language above.

A small, clear, reversible correction of something that exists is direct work: do it, make sure that it works, and report it. It needs no work item. The conditions are in [harness/WORK-CYCLE.md](harness/WORK-CYCLE.md) ("Direct work").

Each other change is a work item:

1. `work-start`: write the goal and the acceptance criteria in `harness/work/`. Read [harness/INVARIANTS.md](harness/INVARIANTS.md) and the related knowledge ([docs/index.md](docs/index.md)).
2. Do the work. Select the method yourself. Write the important decisions in the work file.
3. `verify`: one check of the finished work against the criteria.
4. `demo`. Then wait for the owner's feedback (INV-006).
5. `retro`. The owner accepts or rejects each candidate (INV-007).

States and size: [harness/WORK-CYCLE.md](harness/WORK-CYCLE.md). Phases, tracks, and kinds: [harness/LIFECYCLE.md](harness/LIFECYCLE.md). Principles: [harness/PRINCIPLES.md](harness/PRINCIPLES.md). Registers: [harness/REGISTERS.md](harness/REGISTERS.md).

## Commits

Commit during the work, at each natural boundary. Do not collect the full work item in one commit at the end. A commit on a work branch needs no approval. `git push` needs approval (INV-008).

- One commit has one purpose. If the subject line needs "and" for two purposes, make two commits.
- Boundaries: one acceptance criterion that works, one corrected defect, a move or rename before a change of behavior, a merge of other work, a version change, the records of a decision.
- Each commit works alone. It includes the tests and the documents of its change, the related tests pass, and `scripts/verify` exits with 0. The one exception is a commit that has only new acceptance tests (JC-11).
- Before you start a different feature or bring in other work, commit the work that is complete.
- Do not divide a change when one of the parts does not work alone. Do not rewrite pushed commits to divide them (INV-005).

## Standard commands

- Verify: `scripts/verify`. It shows only failures. The Stop hook runs it when there are uncommitted changes (INV-001). `VERIFY_APP=all scripts/verify` runs all application checks.
- Check the harness: `scripts/harness-check` (`--summary` for one line).
- Size of a change: `scripts/diff-summary [<base>]`.
- Template updates: `scripts/harness-sync --check` (in an application).

## When to stop

Continue until each acceptance criterion has evidence. Stop before that only for one of these:

- A decision that the AI discretion does not cover (PRINCIPLES §6), or an operation that needs approval (INV-008). First do all the work that does not depend on the answer.
- A failure that you cannot correct, or a criterion that you cannot verify (`verify` skill).
- The specification and a test disagree. Do not change the test and do not add a special case to make it pass. Report the conflict to the owner.

If the environment or the harness is broken (a missing file, a credential that does not work, a tool that fails and shows nothing, a rule that is wrong), tell the owner and write it in the work file. Do not hide it behind a workaround: the report is how the harness gets corrected.

## Decisions

- Decide alone what the AI discretion in `docs/product/brief.md` covers. Record it as a provisional decision (PRINCIPLES §6).
- Before you ask about the core value, read `docs/decisions/value-core-cases.md`.
- Ask one decision in one question, with the background, the options, and a recommendation (JC-8).

## Operations that need human approval

The list is INV-008: settings and hooks, `git push`, deployment, publication, messages to outside services, deletion of data that nobody can restore, and the "Approval required" list of the brief.

## Skills

| Skill | When |
| --- | --- |
| `work-start`, `verify`, `demo`, `retro` | Each work item (not direct work) |
| `product-discovery`, `requirements`, `architecture-design`, `build-slice`, `release-check` | The lifecycle phases |
| `pr-guide` | Before a pull request |
| `distill`, `knowledge-intake` | Knowledge |
| `harness-gardening`, `harness-sync`, `review-request` | The harness itself, reviews by other CLIs ([harness/ROUTING.md](harness/ROUTING.md)) |

## Harness

[harness/HARNESS.md](harness/HARNESS.md) describes the harness (structure, schedule, owner, versions). Write each change in [harness/CHANGELOG.md](harness/CHANGELOG.md). Core files come from the template: propose changes upstream (`harness-sync` skill).
<!-- harness:core:end -->

## Known problems

- None yet.
