# Learning candidates (not decided)

The format and the rules are in [../REGISTERS.md](../REGISTERS.md) ("Learning candidates"). The owner accepts, changes, or rejects each candidate.

## Candidates

### L-8: Ask one time for the full route of a job with fixed steps
- Added: 2026-12-30
- Evidence: `20261230-guard-quote-start`, the owner's words: "やり取りが長いな。最後まで完走してmainを最新にしてアーカイブできる状態まで持っていってほしい。" The work of version 1.3.0 had a separate question for the commit, the push, each merge, the retrospective, and the criterion.
- Type: criterion
- Scope: generic
- Proposed location and enforcement level: `docs/decisions/judgment-criteria.md`, level 1
- Overlap or disagreement with current items: JC-8 says one decision in one question. This is one decision about one route, not many decisions in one question. INV-008 stays: the owner approves the operations before they occur, and the question names each one.
- Action: add
- Content: When a job has a known sequence of steps that need approval (commit, push, pull request, merge, retrospective), show the full route in one question at the start and ask for one approval. Then continue without more questions. Stop only for an operation outside the route, a result that is different from the expected one, or a decision that only the owner can make.
- Apply when: The steps are known and the owner asked for the result, not only for one step.
- Do not apply when: The owner limited the request to one step (for example "no push"). A deletion that nobody can restore.
- Background: Each separate question costs an answer of the owner and gives no new information.
- Expected effect: Fewer messages for the same job, with the same approvals.
