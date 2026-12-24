---
name: work-start
description: Use this skill when you start new work that needs a work item (a lifecycle phase, a slice, a feature, a fix with an open decision or a risk, a chore, a harness change). It selects the kind of work and the next lifecycle phase, writes the goal and the acceptance criteria in harness/work/, loads the related knowledge and criteria, and continues from the last handoff. A small, clear, reversible correction is direct work and does not need it (harness/WORK-CYCLE.md).
---

# work-start

Before you change anything, write what to make and how you will know that it is complete. The method is your decision.

## Select the work

- If the change is direct work (`harness/WORK-CYCLE.md`), stop here and do it.
- If the request continues an item in `harness/work/` with `status: in_progress`, use that file and its "Handoff". Ask the owner only if you cannot tell.
- If an item has `status: review`, remind the owner one time that it waits for feedback. Do not wait for the answer.
- Select the kind (`harness/LIFECYCLE.md`, "Kinds of work") and the size (`harness/WORK-CYCLE.md`).
- If the request builds or changes the application, find the first lifecycle artifact that the track needs and that is not `approved`. That phase comes first (INV-009). Tell the owner which phase it is and why. If the owner decided to skip it, obey: write the owner's words in "Decisions" and in `lifecycle_override:` in the frontmatter.

## Write the definition

Copy `harness/templates/work.md` to `harness/work/<YYYYMMDD-short-name>.md`. Write:

- The goal and the non-goals.
- The acceptance criteria. For each one, name the command, the test, or the operation that shows the result. "X works" alone is not a criterion. Use as many as the goal needs: together they must be the full definition of "complete".
- The points where human approval is necessary (INV-008).

## Read what the work needs

- `harness/INVARIANTS.md`, and the core value, the AI discretion, and the approval list in `docs/product/brief.md`.
- The related topics in `docs/index.md`.
- The registers: `grep -nE '^### |^- (Status|Revisit when):' docs/decisions/*.md` lists the criteria, the cases, and the deferred issues with their conditions. Read the entries that are related. If this work meets the "Revisit when" of a deferred issue, tell the owner.

Write the criteria that you applied, and how each one fits, in the work file.

## Questions

Ask only about decisions that the AI discretion does not cover (PRINCIPLES §6, JC-8). Continue with the work that does not depend on the answer.

- If nobody can decide now, add the question to `harness/state/open-questions.md`.
- If you find an issue that you will not solve now, add it to `docs/decisions/deferred-issues.md` as `candidate` and tell the owner.

## During the work

- Write a decision as a subsection of "Decisions" when a different person could have decided differently and the difference matters: two or more real options, a request that did not say what to do, a change of the plan, or a criterion that decided. Write other decisions as one row in the table.
- Update "Progress" at each milestone, so that a different session can continue if this one ends without a warning.
- Write "Handoff" when you stop before the work is complete, because you wait for a person or the session ends. The next session reads it at the start.
- If you remove an acceptance criterion or make it less strict, write the reason in "Decisions" and tell the owner.

When the work is complete, use `verify`, then `demo`. After the owner's feedback, use `retro`.
