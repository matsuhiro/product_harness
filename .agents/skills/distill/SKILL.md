---
name: distill
description: Use this skill at the end of a lifecycle phase, when a file in docs/product/ is longer than 200 lines, or when the owner asks to make records shorter or to keep shared knowledge. It merges the decisions of completed work into docs/knowledge/ (the current state of the system), makes the lifecycle artifacts shorter without loss of accepted behavior, and proposes value-core case candidates. The owner approves the result in one change.
---

# distill

Long artifacts give their details to the next work, and agents and people spend time on small items. This skill keeps the current state in `docs/knowledge/` and makes the artifacts shorter (PRINCIPLES §5).

First read the core value in `docs/product/brief.md`. Use it for each decision below.

## Groups

| Group | What it is | What to do |
| --- | --- | --- |
| 1. Core decision | A decision about the core value, a constraint, or a current rule that the next work needs (security, data, operations, quality targets) | Keep it. Put it in the knowledge. |
| 2. Provisional value | A value that later work or the code can change | Move it to the provisional decisions (`P-<n>`). |
| 3. Detail | Boundary cases, states of each screen | If code and tests cover it, remove it and give the path. If not, keep it. |
| 4. Far from the core value | A feature that the core value does not need now | Do not decide alone. Ask the owner. |

## Procedure

1. Use `work-start` with `kind: chore`. Run `scripts/harness-check`.
2. Read the work items and the retrospectives since the last distill (find the last one with `git log --grep distill` or in `harness/CHANGELOG.md`), and the files in `docs/product/`.
3. Make a list of the items and put each one in a group. Show the list to the owner in one table. Ask about each item of group 4, one question at a time (JC-8).
4. Update the knowledge: for each topic in `docs/knowledge/index.md`, merge the decisions into the current state. If later work or the code replaced a decision, write the current one. Compare each statement with the code. Give the code files in `sources`. Add a `verified` entry.
5. Make the artifacts shorter:
   - Do not change IDs (FR, NFR, AC, P, S). Other files refer to them.
   - A review finding that the owner accepted keeps a destination (PRINCIPLES §8). If it has none, do not remove it.
   - Add one line at the top of each changed artifact: `> <YYYY-MM-DD>: distilled. The previous version is in the git history.`
6. Make a list of the items that a record gave to later work and that the code does not have. Make sure that each one is in "Promises" of `plan.md` (PRINCIPLES §11).
7. Find the decisions that the owner made about the core value (in the "Feedback" and "Decisions" of the work items). Add each new one to `docs/decisions/value-core-cases.md` as `candidate`.
8. If you added a concept or rewrote most of one, give the new text and its `sources` to the `reviewer` subagent. Correct each wrong statement.
9. Find the scripts that read the changed files (`grep -rn <file name> scripts`). Run each one.
10. Use `verify`, then `demo`. The owner accepts or rejects each value-core case candidate.

## Do not

- Do not add new requirements.
- Do not copy details of an artifact into the knowledge.
- Do not set a value-core case to `adopted`. Only the owner does (INV-007).
