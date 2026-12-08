---
name: verify
description: Use this skill to verify a change before you say that the work is complete. It runs scripts/verify, repairs failures, records evidence for each acceptance criterion in the work file, updates the related knowledge, and sends harness changes to an independent reviewer.
---

# verify

A change does not always do what the owner asked. This skill makes sure that it does.

1. Run `scripts/verify`.
2. If it shows a failure, find the cause and correct it. Run `scripts/verify` again. Do not start the next task while it shows a failure (INV-001).
3. Examine each acceptance criterion in the work file. Use a method that gives a clear result: a command, a test, or an operation in the user interface (a screenshot from the browser or the simulator).
4. Write the results in "Evidence": the command and the important part of the output. Set `[x]` only for a criterion with evidence.
5. If you cannot verify a criterion, write that. Do not mark a criterion as complete from a guess.
6. If the same type of failure occurs again, write it in "Evidence". The retrospective can make it a learning candidate.
7. If the work revised a document with input from a different source, make the table of PRINCIPLES §13. Show the removed items to the owner.
8. If the work changed the behavior of the system, find the knowledge about that behavior:
   - Run `grep -rln <changed path> docs/knowledge` to find the concepts that list the path in `sources`. Also read the topics in `docs/knowledge/index.md`.
   - Correct each concept in the same change. Add a `verified` entry with your actor and the current time.
   - If the next work needs a new rule and no concept has it, add a concept (`knowledge-intake` step 3).
   - If no knowledge changes, write the reason in "Evidence".
   - Also find the concepts that list a changed register in `sources` (`docs/decisions/*.md`, `harness/REGISTERS.md`). A decision in a register can make a concept wrong without a code change.
9. If the work changed `harness/`, `scripts/`, a skill, a hook, `AGENTS.md`, or `.claude/settings.json`, use the `reviewer` subagent (`.claude/agents/reviewer.md`). Give it the acceptance criteria and the diff, not your conclusions (PRINCIPLES §8). Correct the problems that it finds, or write why you do not. Write its result in "Evidence". Also do this for work of size `large`.
10. If the work gives an item to a later slice or phase, add it to "Promises" in `docs/product/plan.md` (PRINCIPLES §11).

If you find a problem that `scripts/verify` cannot find, propose a new check in the retrospective.
