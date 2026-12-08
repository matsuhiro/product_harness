# Invariants

All work must obey these invariants. Each item gives the state to keep, not the method.
Each item has `Enforced by:` (the mechanism) and a level (1 to 5). If no mechanism enforces an item, write `[not yet enforced]` and keep the item as work to do.

<!-- harness:core:begin -->
<!-- The core block comes from the harness template. Do not edit it in an application repository: propose the change upstream (harness-sync skill). -->

## Enforcement levels

| Level | Form |
| --- | --- |
| 1 | Document |
| 2 | Automatic load when a condition is true (skill, SessionStart message) |
| 3 | Human approval is necessary (permission `ask`, owner decision) |
| 4 | Check that does not block (WARN) |
| 5 | Automatic block (ERROR in `scripts/verify`, Stop hook, PreToolUse hook) |

## Core invariants (numbers 1 to 99)

## INV-001: Do not stop work before the verification is successful

- Rule: If there are uncommitted changes, `scripts/verify` exits with 0 before the agent stops.
- Enforced by: Stop hook (`harness/hooks/stop_gate.py`). CI runs `scripts/verify` (`.github/workflows/harness-verify.yml`).
- Level: 5

## INV-002: Do a retrospective for each completed work item

- Rule: Each work item with `status: done` has the file `harness/retros/<work-id>.md`.
- Enforced by: `scripts/harness-check` (`cycle`) through `scripts/verify`, and the Stop hook.
- Level: 5

## INV-003: Do not write secrets in the repository

- Rule: API keys, tokens, passwords, private keys, and personal data are not in a file that git tracks or can add. Use environment variables.
- Enforced by: `scripts/harness-check` (`secret`: key patterns) through `scripts/verify`. Permission `deny` for `.env` files. Personal data is not checked.
- Level: 5 for the key patterns, 1 for personal data

## INV-004: Keep one owner for each rule

- Rule: The text of a rule lives in one file. Other files refer to its ID (PRINCIPLES §2).
- Enforced by: `scripts/harness-check` (`hduplicate` WARN, `invref` ERROR).
- Level: 4

## INV-005: Never rewrite shared history or delete work without a person

- Rule: No force push, no `git reset --hard`, no recursive deletion of the root or home folder.
- Enforced by: PreToolUse hook (`harness/hooks/guard_bash.py`) with `harness/guard-patterns.txt`.
- Level: 5

## INV-006: Close a work cycle only after the owner's feedback

- Rule: A work item gets `status: done` only after the owner gave feedback on its demonstration (the "Feedback" section is not empty) and each acceptance criterion is checked. Until then, its status is `review` (`harness/WORK-CYCLE.md`).
- Enforced by: `scripts/harness-check` (`cycle`) through `scripts/verify` and the Stop hook. The SessionStart hook shows each item in `review`.
- Level: 5

## INV-007: Only the owner adopts criteria, cases, and lifecycle artifacts

- Rule: The registers `docs/decisions/judgment-criteria.md` and `docs/decisions/value-core-cases.md` contain as `adopted` only the entries that the owner accepted. A lifecycle artifact in `docs/product/` gets `status: approved` only after the owner approved it, with `approved_by: human:<id>`.
- Enforced by: `scripts/harness-check` (`criteria`, `cases`, `lifecycle`: status values, missing fields, an approval without a `human:` actor). The check cannot see who wrote the entry: the `retro` and `demo` skills record the owner's words.
- Level: 4

## INV-008: Get human approval before operations with outside effect

- Rule: A person approves these operations before they occur:
  - a change to `.claude/settings.json` or to `harness/hooks/`,
  - `git push`, a deployment, a publication, or a message to an outside service,
  - an operation that deletes data that nobody can restore,
  - the operations in the "Approval required" list of `docs/product/brief.md`.
- Enforced by: permission `ask` in `.claude/settings.json` for the settings, the hooks, and `git push` (level 3). The `ask` rules for the settings and the hooks cover only the Edit and Write tools: a Bash command can change these files without a question. The other operations: AGENTS.md and the `release-check` skill (level 1).
- Level: 3 for the permission rules, 1 for the others

## INV-009: Build only from approved upstream artifacts

- Rule: Work of kind `slice` starts only after the artifacts that its track needs are approved (`harness/LIFECYCLE.md`). If the owner asks to skip a phase, the work file records the owner's words in "Decisions" and in `lifecycle_override: <the owner's words>` in its frontmatter.
- Enforced by: `scripts/harness-check` (`lifecycle`: WARN for an active `slice` work item before the approvals). `work-start` step 2.
- Level: 4

<!-- harness:core:end -->

## Project invariants (numbers 101 and higher)

<!-- Add invariants of this project here. Start at number 101. The template never changes this section. -->

None.
