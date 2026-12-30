# Learning candidates (not decided)

The format and the rules are in [../REGISTERS.md](../REGISTERS.md) ("Learning candidates"). The owner accepts, changes, or rejects each candidate.

## Candidates

### L-7: Make and test a protected change in a scratch copy before you ask for approval
- Added: 2026-12-30
- Evidence: `20261230-hooks-and-commits`. The tests and the review in a scratch clone changed the hooks three times (P-1 to P-3) before the owner read the difference. The owner approved one time, and the commits have no difference from the approved text.
- Type: criterion
- Scope: generic
- Proposed location and enforcement level: `docs/decisions/judgment-criteria.md`, level 1
- Overlap or disagreement with current items: INV-008 says that approval is necessary, not what to show. JC-8 says how to ask. No disagreement.
- Action: add
- Content: When a change needs approval before it occurs (INV-008: the settings, the hooks), make the complete change in a scratch copy that nothing uses. Test it there, and do the review of PRINCIPLES §8 there. Then show the owner the difference, the results, and the limits. After the approval, apply exactly that difference, and compare it. If it must change after the approval, ask again.
- Apply when: A change of `.claude/settings.json`, `harness/hooks/`, or a different file that a control of the application protects.
- Do not apply when: A `git push`, a deployment, or a message: a scratch copy cannot show their effect. A change of one line that the owner gave word by word.
- Background: If the owner approves an untested change, each correction after the test needs a new approval, or it goes in without one.
- Expected effect: One approval for each protected change. The owner approves the text that goes in.
