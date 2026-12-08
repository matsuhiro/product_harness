---
name: work-start
description: Use this skill when you start any new work in this repository (a lifecycle phase, a slice, a feature, a fix, a chore, a harness change). It selects the kind of work and the next lifecycle phase, writes the work definition in harness/work/, loads the related knowledge, invariants, criteria, and cases, and continues from the last handoff.
---

# work-start

Before you change anything, write what to make and how you will know that it is complete.

1. Find the work items in `harness/work/` with `status: in_progress` or `status: review`.
   - For an `in_progress` item, read its "Handoff". Ask the owner: "Does the new work continue that item?"
   - For a `review` item, ask the owner for the feedback one time. If the owner does not give it, keep the item in `review` and continue.
2. Select the kind of work (`harness/LIFECYCLE.md`, "Kinds of work"). For `slice` work, make sure that the artifacts of the track are approved (INV-009). If the owner decided to skip one, write `lifecycle_override: <the owner's words>` in the frontmatter.
   - If the request builds or changes the application, find the next phase of the track: the first lifecycle artifact in `docs/product/` that the track needs and that is not `approved`.
   - If that phase is not done, start the work of that phase first (INV-009). Tell the owner which phase comes first and why.
   - If the owner asks to skip a phase, obey. Write the owner's words in "Decisions".
3. Copy `harness/templates/work.md` to `harness/work/<YYYYMMDD-short-name>.md`. Write the frontmatter: `kind`, `size` (`harness/WORK-CYCLE.md`).
4. Write the work definition:
   - Goal and non-goals.
   - Acceptance criteria: 3 to 7 items. For each item, give a command, a test, or an operation that shows the result. "X works" alone is not a criterion.
   - Verification: `scripts/verify` and the checks that are only for this work.
   - Points where human approval is necessary (INV-008).
5. Read the knowledge that you need:
   - `harness/INVARIANTS.md`.
   - The core value, the AI discretion, and the approval list in `docs/product/brief.md` (if it exists).
   - From `docs/index.md`, only the knowledge that is related to this work.
   - `docs/decisions/judgment-criteria.md`, `docs/decisions/value-core-cases.md`, and `docs/decisions/deferred-issues.md`. If a deferred issue is related, or this work meets its "Revisit when" condition, tell the owner at the start.
   - Write what you read in "Knowledge that we read". Write each criterion that you apply, and how it fits, in "Criteria that we applied".
6. Ask questions only about decisions that the AI discretion does not cover (PRINCIPLES §6). Ask one decision in one question (JC-8).
   - If nobody can decide now, add the question to `harness/state/open-questions.md`.
   - If you find an issue that you will not solve now, add it to `docs/decisions/deferred-issues.md` as `candidate` and tell the owner.
7. During the work, update "Progress", "Decisions", and "Evidence". Before the context becomes long, write "Handoff".
   - Write an important decision as a subsection of "Decisions" (the format is in the template). A decision is important if you selected one of two or more options, if the request did not say what to do, if it balances quality, cost, or speed, if it applies a criterion or a case, if it changes the plan, or if it can help in a different work item.
   - Write other decisions as one row in the table.
8. When the work is complete, use `verify`, then `demo`. After the owner's feedback, use `retro`.

Do not remove acceptance criteria or make them less strict without a record. If you change one, write the reason in "Decisions" and tell the owner.
