# Registers

This file is the only definition of the registers: their purpose, their format, their status values, and who writes them. The register files hold only the entries and one line that points here. `scripts/harness-check` reads the field names below. Do not translate the field names.

| Register | File | ID | Writer | Who adopts |
| --- | --- | --- | --- | --- |
| Judgment criteria | `docs/decisions/judgment-criteria.md` | `JC-<n>` | `retro` (after the owner's yes) | The owner (INV-007) |
| Value-core cases | `docs/decisions/value-core-cases.md` | `VC-<n>` | `distill`, `retro` (as `candidate`) | The owner (INV-007) |
| Deferred issues | `docs/decisions/deferred-issues.md` | `D-<n>` | any skill (as `candidate`) | The owner sets `deferred` |
| Open questions | `harness/state/open-questions.md` | `Q-<n>` | any skill | The named person decides |
| Learning candidates | `harness/learnings/inbox.md` | `L-<n>` | `retro` | The owner accepts or rejects |
| Promotion log | `harness/learnings/promotion-log.md` | `L-<n>` | `retro` | none (a log) |
| Cycle metrics | `harness/state/cycle-metrics.md` | none | `retro` step 9 | none (a log) |
| Provisional decisions | `docs/product/requirements.md`, `docs/product/plan.md` | `P-<n>` | the AI (PRINCIPLES §6) | The owner can change one at any time |
| Upstream proposals | `harness/upstream/<YYYYMMDD>-<slug>.md` | file name | `harness-sync` skill | The template owner |

Numbers are never used again. A closed entry stays in its file with its final status.

## Judgment criteria (JC)

A judgment criterion is a general rule for a decision that the owner agreed to, so that the agent decides the same way next time without a question. A decision about the core value is a value-core case, not a criterion.

```markdown
### JC-<n>: <the criterion in one line>
- Status: candidate | adopted | rejected | superseded
- Scope: generic | project
- Content:
- Apply when:
- Do not apply when:
- Background:
- Expected effect:
- Decided by: <human:<id>, YYYY-MM-DD>
- Source: <retrospective file, message, or the origin project>
- History: <updates and merges, or "none">
```

- Use: at the start of work, read the related criteria and write their IDs in "Criteria that we applied" of the work file. Do not apply a criterion only because it exists: make sure that its conditions agree with the current work.
- If the owner's explicit request is different from a criterion, obey the request. Propose an update of the criterion in the retrospective.
- Do not remove an old criterion. Set `Status: superseded` and give the ID that replaces it.
- `Scope: generic` means that the criterion is useful in any application. `scripts/new-app` copies the generic criteria of the template into a new application.
- Numbers: the generic criteria of the template use JC-1 to JC-99. An application numbers its own criteria from JC-101. `scripts/harness-sync` adds a new generic criterion of the template with `Status: candidate`. The owner sets `adopted` or `rejected` (INV-007). A different title under the same number is a conflict that the sync reports.

## Value-core cases (VC)

A value-core case records a decision of the owner about the core value (`docs/product/brief.md`), so that nobody asks the same question again.

```markdown
### VC-<n>: <the question, short>
- Status: candidate | adopted | superseded
- Question:
- Decision:
- Reason:
- Core value item: <the item of the core value in brief.md>
- Applies to:
- Does not apply to:
- Decided by: <human:<id>, YYYY-MM-DD>
- Source:
- Revisit when:
```

- Before you ask the owner a question about the core value, find an adopted case that answers it. If one exists, apply it, give its ID, and do not ask.
- A review finding on the same question gives only the case ID and whether its "Revisit when" condition applies.

## Deferred issues (D)

A deferred issue is a problem that the owner decided to think about later. The list makes sure that it comes back when it becomes important.

```markdown
### D-<n>: <the issue in one line>
- Status: candidate | deferred | revisit | resolved | dropped
- Found: <YYYY-MM-DD, where>
- Content:
- Reason to wait:
- Revisit when: <an event that you can see, for example "before the first public release" or "when the database is larger than 500 MB">
- Risk if ignored:
- Decided by:
- Result: <for resolved or dropped>
```

- "Revisit when" is necessary. If you cannot write an event that you can see, decide the issue now or make it an open question with a date.
- The AI adds issues as `candidate`. The owner sets `deferred` or decides the issue now. When the condition occurs, set `revisit` and ask the owner.
- The `work-start`, `release-check`, and `harness-gardening` skills read the list.

## Open questions (Q)

A question that nobody can answer now. One table row:

| ID | Question | Type | Decided by | Necessary by | Status |
| --- | --- | --- | --- | --- | --- |

Status is `open`, `decided: <answer> (<date>)`, or `cancelled`.

## Learning candidates (L) and the promotion log

```markdown
### L-<n>: <the learning in one line>
- Added: <YYYY-MM-DD>
- Evidence: <work-id, file, command output, or other primary information>
- Type: knowledge | rule | skill | check | criterion
- Scope: generic | project | <folder> | <kind of work>
- Proposed location and enforcement level: <for example: harness-check, level 4>
- Overlap or disagreement with current items: <none, or the item>
```

A candidate of type `criterion` also has the JC fields `Action` (add, update JC-<n>, merge JC-<n>), `Content`, `Apply when`, `Do not apply when`, `Background`, and `Expected effect`.

- When the owner decides, remove the candidate from the inbox. Add one row to the promotion log: `| Date | L-<n> | accepted / changed / rejected | Where it went | The owner's words |`.
- A candidate must have evidence from primary information, a lesson that is useful again, a clear scope, no conflict with a current item, an effect that you can see in the next work, and an owner. If it does not, keep it in the inbox.

## Cycle metrics

One row for each work item, written in `retro` step 9. The rows show if the owner gives fewer corrections and instructions as the cycles continue.

| Date | Work item | Kind | Size | Corrections | Added instructions | Demo rounds | Criteria applied | Criteria agreed | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

- Corrections: messages where the owner said that a result or a decision was wrong. `harness/events.jsonl` has candidates. Count only the real corrections.
- Added instructions: messages where the owner added a requirement after the work started.
- Demo rounds: the number of demonstrations until the owner accepted the result.
- Count. Do not estimate. Write "unknown" for a value that you cannot get.

## Provisional decisions (P)

A decision that the AI made alone under the AI discretion (PRINCIPLES §6). One line in the "Provisional decisions" list of the artifact: `- P-<n>: <decision> (reason: <one line>; revisit when: <event or "any time">)`. Other files refer to it by ID.

## Upstream proposals

A learning from an application that is useful in any application. The `harness-sync` skill writes it from `harness/templates/upstream.md` after the owner accepted the learning. The template repository reads it as the input of a `harness` work item.
