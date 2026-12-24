# Retrospective: 20261224-first-gardening

- Date: 2026-12-24
- Work item: [../work/20261224-first-gardening.md](../work/20261224-first-gardening.md)
- Kind and size: gardening, normal
- The owner's feedback: "OK" to the demonstration (2026-12-24).

## What occurred

| Type | Description | Evidence |
| --- | --- | --- |
| Correction from the owner | None | The conversation |
| Verification failure or rework | The reviewer found that the new hook pattern lost one behavior of the old code (an agent report that quotes its own closing tag), and that it was slow on unusual long input. Both are corrected. | Work item "Evidence", independent review of G-1 |
| Information that was not available | The exact text that the client gives to the hook for an agent report. Not verified. | The same section |
| Knowledge that did not help or was wrong | None. The `stale` warning came from two lines of text that changed no statement. | `git diff 0078dfc HEAD -- harness/skeleton` |
| Rule, step, or record of the harness that cost work for nothing | None found | |
| Method that gave good results | (1) A read of the recorded events, not only their count, showed that the one event was false. (2) One review of a small hook change found a regression that the self-test of the author did not find. (3) Four decisions, one in each question, got four answers with no question back (JC-8). | Work item "Proposals", "Decisions", "Evidence" |

## KPT

- Keep: One independent review for a hook change, also when it is small. Read the content of a record before you trust its count.
- Problem: The first version of the hook replaced three old conditions with one pattern. It did not keep all their behavior.
- Try: Before you replace a condition in code, write a test for each behavior of the old condition.
- Learning: The self-test had no case for an agent report, so the loss gave no sign.
- Decision: none.

## Root causes

| Problem or correction | Why the first decision was not correct | Cause type | Mechanism that prevents it |
| --- | --- | --- | --- |
| The new pattern lost the rule for a prompt that starts with `<agent-message` | The old rule had no test, and I did not list what it did | E | The new self-test case. The review of PRINCIPLES §8 found it before the commit. |
| The hook recorded the text of a client button as a correction | The hook had a fixed list of tags, and the client has more tags | E | Version 1.1.1 and its self-test cases |

## Judgment criteria candidates

- None. JC-10 already asks for a list of the old duties when a process becomes shorter. One event in code is not a sufficient reason to make it wider.

## Learning candidates

- None. The two problems have a correction and a self-test case, and the current review rule worked.

## One-time items

- The work file said that no independent review was necessary. This was true before the owner approved the hook change, and not after it. Corrected.
