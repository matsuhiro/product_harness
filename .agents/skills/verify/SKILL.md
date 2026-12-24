---
name: verify
description: Use this skill one time when the work of a work item is finished, before the demonstration. It checks the finished work against each acceptance criterion with evidence, handles failures of scripts/verify, updates the related knowledge, and says which changes get an independent review.
---

# verify

This is the one completion check of a work item. It answers one question: does the finished work meet its acceptance criteria? You can run tests and `scripts/verify` at any time during the work. That does not need this skill.

## Criteria

- Show each acceptance criterion with a method that gives a clear result: a command, a test, or an operation in the user interface (a screenshot from the browser or the simulator).
- Write the command and the important part of its output in "Evidence". Set `[x]` only for a criterion with evidence. A result from earlier in the work is evidence if nothing that it covers changed after it.
- If you cannot verify a criterion, write that and the reason. The owner decides what to do.

## Failures

- `scripts/verify` must exit with 0 (INV-001). Correct the cause of each failure that it shows.
- Do not remove or weaken a check to make it pass. If the check is wrong, tell the owner.
- If the same failure stays after three different corrections, or its cause is outside this work, stop and report. Tell the owner the failure, what you tried, and the options. The item stays `in_progress`: do not say that the work is complete. More attempts of the same type rarely help.

## Knowledge

If the work changed the behavior of the system, the knowledge about it must be correct in the same change:

- `grep -rln <changed path> docs/knowledge` finds the concepts that list the path in `sources`. A changed register (`docs/decisions/*.md`, `harness/REGISTERS.md`) can also be a source.
- Correct each concept and add a `verified` entry with your actor and the current time.
- If the next work would go wrong without a new rule, add a concept (`knowledge-intake` step 3).
- If the work gives an item to a later slice or phase, add it to "Promises" in `docs/product/plan.md` (PRINCIPLES §11).
- If the work revised a document with input from a different source, make the table of PRINCIPLES §13.

## Independent review

PRINCIPLES §8 says which changes get a review. For such a change, give the `reviewer` subagent (`.claude/agents/reviewer.md`) the acceptance criteria and the diff, one time, when the work is finished. Correct each finding, or write why you do not. Write the result in "Evidence".

If you found a problem that `scripts/verify` cannot find, propose a check in the retrospective.
