# Retrospective: 20261230-guard-quote-start

- Date: 2026-12-30
- Work item: [../work/20261230-guard-quote-start.md](../work/20261230-guard-quote-start.md)
- Kind and size: fix, small
- The owner's feedback: the exchange was too long. Finish the work without more questions (2026-12-30).

## KPT

- Keep: a sync in a scratch copy with an independent review found the defect before the application had it.
- Problem: (1) version 1.3.0 had a new pattern for line breaks, but its comparison had no line break. (2) The owner answered a separate question for each step.
- Try: compare a pattern with input that has the property that the pattern is about, and with real commands.
- Learning: a protection also needs examples of safe commands near the new case.
- Decision: none. L-8 waits for the owner.

## Root causes

| Problem or correction | Why the first decision was not correct | Cause type | Mechanism that prevents it |
| --- | --- | --- | --- |
| Version 1.3.0 refused safe commands | The safe examples of the test had no quoted deletion before a second quoted text | E | The new cases in `test_deletion_patterns` |
| Too many separate questions | JC-8 was applied to each step of a known route | D | L-8 |

## Judgment criteria candidates

- L-8 (Type: criterion, action: add): ask one time for the full route of a job with fixed steps.

## Learning candidates

- None.
