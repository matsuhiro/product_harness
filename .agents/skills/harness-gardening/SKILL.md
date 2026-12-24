---
name: harness-gardening
description: Use this skill for the periodic review of the harness (every 14 days, or when scripts/harness-check shows a gardening warning), and after a model or tool update. It finds stale knowledge, unused or duplicate rules, rules without enforcement, undecided candidates, conventions that do not agree with the code, deferred issues whose condition occurred, and template updates, and proposes changes for the owner to approve.
---

# harness-gardening

If nobody keeps the knowledge and the rules correct, they become wrong and their number increases. Review them in small steps at regular intervals.

0. Use `work-start` with `kind: gardening`. `scripts/harness-check` (`gardening`) counts only these work items.
1. Run `scripts/harness-check`. Make a list of the errors and warnings.
2. Also examine:
   - The undecided candidates in `harness/learnings/inbox.md`.
   - Failures that occur again in recent files in `harness/retros/`.
   - Patterns in the corrections in `harness/events.jsonl`.
   - The `[not yet enforced]` items in `harness/INVARIANTS.md`.
   - The trend in `harness/state/cycle-metrics.md`: do corrections and added instructions decrease?
   - The structure that cost work and changed nothing: the root causes of type G in the retrospectives, and records that nobody read later.
3. Make a proposal for each item:
   - Stale knowledge: examine the evidence. Add a `verified` entry, correct the text, or set `status: deprecated`.
   - Knowledge or rules that nobody uses, duplicates, or rules that cause confusion: merge or remove them.
   - A violation that occurred again: one enforcement level higher.
   - A check with many false results: correct it, or one level lower.
   - A new or changed check: follow PRINCIPLES §4 and JC-6.
   - Always-loaded files over the budget: move text to `docs/` or to a skill.
4. Compare the conventions and the design rules with the code:
   - The "Rules that the tools enforce" in `docs/knowledge/coding-conventions.md` must agree with the configuration files. If they do not, find which side changed. Propose a correction, or tell the owner that a configuration changed without a decision.
   - Read the code that changed since the last gardening (`git log --since=<date> --name-only`). Find code that does not follow a convention, and a new pattern in two or more places that no document describes.
   - If a convention is broken again, propose a linter rule (level 5). Run the rule on the current code first. Write the reason of the rule (the failure it prevents) next to it in the configuration.
   - A convention with `status: draft` that the code followed since the last gardening: propose `status: stable` with a `verified` entry.
5. After a milestone since the last gardening, find the statements that say that it does not exist yet (PRINCIPLES §10).
6. Read `docs/decisions/deferred-issues.md`. For each `deferred` issue, check if its condition occurred. If it did, set `revisit` and ask the owner. Ask the owner to decide each `candidate`.
7. Template: run `scripts/harness-sync --check` (`--from <template path>` if `harness/template.local.json` is missing). If the template has a newer version, propose a sync (`harness-sync` skill). List the upstream proposals in `harness/upstream/` that wait.
8. If the model or a primary tool changed since the last row of "Model and versions" in `harness/HARNESS.md`: add a row, and look for structure that the new model does not need (PRINCIPLES §14).
   - In Claude Code, `/doctor prompt-audit` and the `claude-api` skill (`prompt-audit`) find old patterns in the instruction files. Their findings are proposals. Do not remove an enforced limit, an approval, or an adopted criterion because of them.
   - Measure before you decide: do the same tasks with the old and the new text on scratch copies, with the same model and effort. Include a task where the check that you want to remove had found a failure. Compare the result, the cost, the time, and the corrections.
   - A small sample shows the cost better than the quality. Say how many runs the comparison has.
9. Show the proposals to the owner, one decision in one question (JC-8). Apply only the approved ones. Write each applied change in `harness/CHANGELOG.md`, also removals and rules that became less strict.
10. Use `verify`, then `demo`.
