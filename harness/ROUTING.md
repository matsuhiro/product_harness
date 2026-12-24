# Verification and review routing

This file gives the standard verification layers and the procedure for an optional review by a different agent CLI (for example `codex`). A person sends each cross-CLI request by hand. No program sends messages between CLIs.

## Standard verification layers

| Layer | Mechanism | What it verifies |
| --- | --- | --- |
| Automatic checks | `scripts/verify` (the harness rules and `harness/app-checks.txt`), CI (`.github/workflows/harness-verify.yml`) | Harness condition, format, lint, types, build, tests |
| Behavior in the real environment | The end-to-end tests that the design selects (for example a real browser), listed in `harness/app-checks.txt` | Behavior that unit tests do not show: headers, cookies, forms, concurrency |
| Pull request guide | `pr-guide` skill, `scripts/diff-summary` | Size, AI decisions to judge, risky line ranges, items not verified |
| Independent review | `.claude/agents/reviewer.md` (Claude subagent), for the changes that PRINCIPLES §8 names | Acceptance criteria and invariants, from the files and the diff, in a clean context |
| Owner | `demo` skill | Value, completeness, and the decisions that only the owner makes |

## Optional cross-CLI review

Use a different CLI when the owner wants a strict second opinion from a different model: critical designs, security-sensitive diffs, harness rule changes, flows that hold money or personal data.

The reviewer must not be the tool that wrote the artifact.

| Artifact | Review points |
| --- | --- |
| Lifecycle artifact (`docs/product/`) | Missing requirements, contradictions, acceptance criteria that you cannot test, conflicts with the core value |
| Design (`docs/knowledge/architecture.md`, ADRs) | Risks, missing failure cases, a simpler option |
| Code or test diff | Defects, edge cases, missing tests, security |
| Harness change (`AGENTS.md`, `harness/`, `scripts/`, skills, hooks) | Conflicts with `harness/INVARIANTS.md`, duplicate rules (INV-004), broken links |

## Procedure

1. In the author CLI, ask for a review request. The `review-request` skill writes `harness/reviews/requests/<YYYYMMDD>-<target>-<reviewer>.md` from `harness/templates/review-request.md` and shows one line for the reviewer CLI.
2. In the reviewer CLI, type: `harness/reviews/requests/<file>.md を処理して` (or the same request in the language of the owner).
3. For round 2, ask the author for a round 2 request.

## Rules for the reviewer

- Read the request file first. Use its target, context, points, and output path.
- Do not edit the target. Write only the review file from `harness/templates/review.md`. Then set `status: done` in the request file.
- For each finding, write the severity (High, Medium, Low), the location (`file:line`), the problem, and a correction.
- If you cannot verify a point, write "cannot verify". Do not guess.
- Read `docs/decisions/value-core-cases.md`. If a finding touches a case, give the case ID and state only whether its "Revisit when" condition applies.
- Do not write secrets or personal data (INV-003).

## Rules for the loop

1. The owner reads the review file and decides which findings to accept.
2. The author corrects the accepted findings.
3. At most 2 rounds for one artifact (PRINCIPLES §8). Then the owner decides.
4. If the owner rejects a High finding, write the reason in the review file.
