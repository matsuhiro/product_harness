# product_harness

product_harness is a template of a harness for AI agents that build applications. `scripts/new-app` copies the harness into a new application repository. Each application improves its own harness through retrospectives and sends generic learnings back here as upstream proposals. This repository also uses the harness for its own work.

- Owner: `human:matsuhiro`. Write all messages to the owner (questions, reports, demonstrations) in Japanese.
- The core value and the AI discretion: [docs/product/brief.md](docs/product/brief.md).
- The structure of the template (core files, core blocks, skeleton, sync): [docs/knowledge/template-architecture.md](docs/knowledge/template-architecture.md).

## Project commands

- Make an application: `scripts/new-app <folder> --name <name> --owner <id>`.
- Self-test of the template: `python3 tests/selftest.py` (`scripts/verify` runs it, `harness/app-checks.txt`).
- A change to a core file (`harness/manifest.txt`) increases `harness/VERSION` and adds a row to `harness/CHANGELOG.md` (`harness-sync` skill, "Take in upstream proposals").
- Text in `harness/skeleton/` becomes the first version of an application file. Keep it short and generic.

<!-- harness:core:begin -->
## How to work

Write code, commands, and identifiers as they are. Write messages to the owner in the language above.

1. `work-start`: select the kind of work and the lifecycle phase. Write the work definition in `harness/work/`.
2. Read only the related knowledge: start at [docs/index.md](docs/index.md). Always read [harness/INVARIANTS.md](harness/INVARIANTS.md).
3. Make small changes. Write the important decisions in the work file. Run `scripts/verify` and correct each failure.
4. `verify`.
5. `demo`. Then wait for the owner's feedback (INV-006).
6. `retro`. The owner accepts or rejects each candidate (INV-007).
7. Use the agreed criteria in the next cycles.

States and size: [harness/WORK-CYCLE.md](harness/WORK-CYCLE.md). Phases, tracks, and kinds: [harness/LIFECYCLE.md](harness/LIFECYCLE.md). Principles: [harness/PRINCIPLES.md](harness/PRINCIPLES.md). Registers: [harness/REGISTERS.md](harness/REGISTERS.md).

## Standard commands

- Verify: `scripts/verify`. It shows only failures. Do not stop while it shows a failure (INV-001). `VERIFY_APP=all scripts/verify` runs all application checks.
- Check the harness: `scripts/harness-check` (`--summary` for one line).
- Size of a change: `scripts/diff-summary [<base>]`.
- Template updates: `scripts/harness-sync --check` (in an application).

## Decisions

- Decide alone what the AI discretion in `docs/product/brief.md` covers. Record it as a provisional decision (PRINCIPLES §6).
- Before you ask about the core value, read `docs/decisions/value-core-cases.md`.
- Ask one decision in one question, with the background, the options, and a recommendation (JC-8).

## Operations that need human approval

The list is INV-008: settings and hooks, `git push`, deployment, publication, messages to outside services, deletion of data that nobody can restore, and the "Approval required" list of the brief.

## Skills

| Skill | When |
| --- | --- |
| `work-start`, `verify`, `demo`, `retro` | Each work item |
| `product-discovery`, `requirements`, `architecture-design`, `build-slice`, `release-check` | The lifecycle phases |
| `pr-guide` | Before a pull request |
| `distill`, `knowledge-intake` | Knowledge |
| `harness-gardening`, `harness-sync`, `review-request` | The harness itself, reviews by other CLIs ([harness/ROUTING.md](harness/ROUTING.md)) |

## Harness

[harness/HARNESS.md](harness/HARNESS.md) describes the harness (structure, schedule, owner, versions). Write each change in [harness/CHANGELOG.md](harness/CHANGELOG.md). Core files come from the template: propose changes upstream (`harness-sync` skill).
<!-- harness:core:end -->

## Known problems

- None yet.
