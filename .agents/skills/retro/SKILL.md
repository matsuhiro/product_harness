---
name: retro
description: Use this skill after the owner gives feedback on the demonstration of a work item, or after the owner corrected you more than one time during the work. It does a retrospective (Keep, Problem, Try, Learning, Decision), finds the root causes of corrections, proposes judgment criteria and learning candidates for the owner to accept or reject, applies the accepted ones, and closes the work item.
---

# retro

The goals: do not make the same mistake again, keep the methods that gave good results, and make the owner give fewer instructions and corrections in the next cycles.

Start after the owner's feedback on the demonstration (INV-006). If there is no feedback, ask for it.

If the owner corrected you more than one time before the demonstration, do a short retrospective: steps 1 to 6 only. Do not write the metrics row and do not change the status. The full retrospective adds to the same file later.

## Scale

- `size: small`: one line for each KPT item, and a root cause row only for a correction. If there was no correction and no surprise, write that in one line. That is a complete retrospective.
- `size: normal` or `large`: all steps. Write only what the work showed. An empty row or "none" is a correct result.

## Procedure

1. Collect the materials: the work file (also "Problems of the environment or the harness"), the diff, the verification results, the entries in `harness/events.jsonl` for the period of the work, and the corrections and added instructions of the owner in the conversation.
2. Copy `harness/templates/retro.md` to `harness/retros/<work-id>.md`. Complete "What occurred" and "KPT". Separate facts, inferences, hypotheses, and items that you did not verify.
3. Find the root causes. Write one row for each problem, each correction, and each added instruction.
   - Ask "why" until you find a cause that a mechanism can correct.
   - Select a cause type (the list is in the template). Each type points to a different mechanism: A ask earlier, B load the item automatically or check it, C a new criterion, D an update of a criterion, E a new check, G remove or correct the rule.
   - Also look for the harness as the cause: a rule, a step, a record, or a review that cost work and changed nothing in the result. That is type G, also when the owner did not complain.
4. Make judgment criterion candidates from the important decisions and the root causes.
   - Make each candidate general, useful in a different work item. Set `Scope: generic` if it is useful in any application.
   - A candidate about the core value is a value-core case candidate, not a criterion.
   - Add each candidate to `harness/learnings/inbox.md` with `Type: criterion` (the format is in `harness/REGISTERS.md`).
   - If there is no candidate, write "none" and the reason.
5. Make learning candidates for other changes to the harness (knowledge, rules, skills, checks).
   - Before you propose more text, look for a better correction: remove or correct a rule that exists, give a missing fact, add a check, or increase the effort setting (PRINCIPLES §14). One event is usually not a reason for a permanent rule.
   - Write one-time events only in "One-time items".
   - An open issue that the work did not solve goes to `docs/decisions/deferred-issues.md` as `candidate`.
   - For a lesson that is useful again, add a candidate to the inbox with a location and an enforcement level (`harness/INVARIANTS.md`). If the same violation occurred before, propose a level one step higher.
6. Show the candidates to the owner. Ask the owner to accept, change, or reject each one, one decision in one question (JC-8, INV-007).
7. Apply the accepted candidates:
   - A criterion goes to `docs/decisions/judgment-criteria.md` with `Status: adopted`. For an update or a merge, set the old entry to `superseded`.
   - Other candidates go to their location: `docs/knowledge/`, `harness/INVARIANTS.md` (project section), a skill, a hook, `harness/guard-patterns.txt`, `harness/app-checks.txt`, or `scripts/`.
   - Remove the candidate from the inbox. Add a row to `harness/learnings/promotion-log.md`. Add a row to `harness/CHANGELOG.md`. Update `Enforced by:` in `harness/INVARIANTS.md`.
   - If an accepted candidate has `Scope: generic`, use the `harness-sync` skill ("Send a learning upstream").
8. If the owner does not decide, keep the candidate in the inbox.
9. Add one row to `harness/state/cycle-metrics.md` (the rules are in `harness/REGISTERS.md`). If the owner did not decide a candidate yet, write "pending" and update it later.
10. Set `status: done` in the work file.

If you cannot write to a file, do not say that you saved the item. Show the text to the owner.

## Do not

- Do not add or change rules, knowledge, or criteria without the owner's approval.
- Do not copy work logs into the knowledge without changes.
- Do not write only "be careful next time". Find a mechanism that can prevent the problem.
- Do not learn only from failures. A method that gave good results is also a candidate.
