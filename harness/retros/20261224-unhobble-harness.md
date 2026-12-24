# Retrospective: 20261224-unhobble-harness

- Date: 2026-12-24
- Work item: [../work/20261224-unhobble-harness.md](../work/20261224-unhobble-harness.md)
- Kind and size: harness, large
- The owner's feedback: "OK" to the demonstration (2026-12-24).

## What occurred

| Type | Description | Evidence |
| --- | --- | --- |
| Correction from the owner | None | The conversation |
| Verification failure or rework | (1) The first conditions of direct work let two runs build a new feature that changes stored data with no record. (2) The reviewer found that direct work bypassed the independent review for code that deletes data (H1), the lists of approvals, the controls, and the knowledge update (M1 to M3). (3) The rewritten skills lost three useful parts (M5, M6, L4). | Work item "AC3: comparison", "Independent review" |
| Information that was not available | The `claude` CLI login had expired, so the hooks did not run in the comparison. | Work item "Problems of the environment or the harness" |
| Knowledge that did not help or was wrong | One reason in the audit was wrong ("Handoff": notes that nobody reads). The SessionStart hook shows them. | M6 |
| Rule, step, or record of the harness that cost work for nothing | The records and the wait for a small fix (version 1.0.0): direct work used approximately 17% fewer tokens and 40% less time for the same result. | Work item "AC3: comparison" |
| Method that gave good results | (1) The same tasks on the old and the new template found a defect that a read of the text did not find. (2) One review of the finished change found 1 High and 6 Medium findings. (3) One run aimed at the High finding showed that the correction works. | The same sections |

## KPT

- Keep: Compare the old and the new harness on the same tasks. One independent review at the end for `large` work.
- Problem: The new shortcut dropped duties of the process that it replaced. The author saw this only after the runs and the review.
- Try: Before a shortcut is added, list each duty of the full process and mark it as kept or dropped.
- Learning: Text that becomes shorter loses behavior without a sign. PRINCIPLES §13 asks for a table of old items only for a revision with outside input.
- Decision: L-4 (new criterion, below).

## Root causes

| Problem or correction | Why the first decision was not correct | Cause type | Mechanism that prevents it |
| --- | --- | --- | --- |
| Direct work bypassed the review, the approval lists, the controls, and the knowledge update | The conditions described the size of a change. Nobody listed which duties the skipped steps (`work-start`, `verify`) had. | C | L-4 |
| Direct work took a new feature | The conditions did not name the kind of change. The same missing list: `LIFECYCLE.md` gives a duty for `feature`. | C | L-4 |
| The rewritten skills lost useful parts | The same cause: no list of the old items. | C | L-4 |
| Nothing noticed the change of the main model | `harness-gardening` step 8 depends on memory (JC-5). | E | L-5 |

## Judgment criteria candidates

- L-4 (Type: criterion): list the duties of a process before you add a shortcut around it. Accepted as JC-10 on 2026-12-24 ("採用する").
- DEC-1 and DEC-2 of the work item: none. Their rules are already in `WORK-CYCLE.md` and PRINCIPLES §8.

## Learning candidates

- L-5 (Type: check): the SessionStart hook shows a model that `harness/HARNESS.md` does not have. Accepted and applied on 2026-12-24 ("適用する").

## One-time items

- The expired CLI login. The owner can run `claude auth login`.
- Open issue: D-5 in `docs/decisions/deferred-issues.md` (the effect of version 1.1.0 on quality is not measured).
