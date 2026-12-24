# Retrospective: 20261224-architecture-guide

- Date: 2026-12-24
- Work item: [../work/20261224-architecture-guide.md](../work/20261224-architecture-guide.md)
- Kind and size: chore, small
- The owner's feedback: "OK" to the demonstration (2026-12-24).

## What occurred

| Type | Description | Evidence |
| --- | --- | --- |
| Correction from the owner | None | The conversation. The one event in `harness/events.jsonl` for this date is from a different session. |
| Verification failure or rework | None | `VERIFY_APP=all scripts/verify` exits with 0 |
| Rule, step, or record of the harness that cost work for nothing | The command guard refused a harmless shell command, because the text of the guide named a refused command. The file text was sent a second time. | Work item, "Problems of the environment or the harness" |
| Method that gave good results | Before the page was saved, a search for outside addresses found the web fonts. They did not agree with the owner's words "外部には出さず". | Work item, "Decisions" and AC-2 |

## KPT

- Keep: Compare the finished file with the exact words of the owner's request before you save it.
- Problem: The guide can become wrong when the code changes, and no check gives a warning.
- Try: Write a long text file with the Write tool, not with a shell command.
- Learning: The command guard reads the full text of a shell command, also the text that the command only writes to a file.
- Decision: none.

## Root causes

There was no correction and no added instruction.

## Judgment criteria candidates

- None. No decision of this work gives a new general rule.

## Learning candidates

- None. The refusal of the guard occurred one time, and a change that makes the guard less strict has a larger risk than the cost.

## One-time items

- The refusal of the command guard. If it occurs again, propose a correction of the patterns.
- The guide has no check for old content: D-6 in [../../docs/decisions/deferred-issues.md](../../docs/decisions/deferred-issues.md) (deferred by the owner, 2026-12-24).
