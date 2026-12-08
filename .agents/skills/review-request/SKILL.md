---
name: review-request
description: Use this skill when the owner asks for a review by a different agent CLI (for example codex), or for a round 2 request. It writes a request file in harness/reviews/requests/ and shows the one line that the owner types in the reviewer CLI. Also use it in the reviewer CLI to process a request file.
---

# review-request

Follow `harness/ROUTING.md`. Use this skill only after the owner asks.

## Write a request (author CLI)

1. Find the artifact. Use the artifact that the owner names, or the artifact of the current work item. If you cannot find it, ask.
2. Select the reviewer. If the reviewer is the tool that wrote the artifact (`harness/ROUTING.md`), tell the owner and stop.
3. Copy `harness/templates/review-request.md` to `harness/reviews/requests/<YYYYMMDD>-<target>-<reviewer>.md`. For round 2, add `-r2` before `.md`.
4. Complete each field:
   - Target: the exact paths, or a diff range.
   - Context: the inputs that the artifact must agree with. Always add `docs/product/brief.md` and `docs/decisions/value-core-cases.md`.
   - Points to examine first: the risks that you know, or "none".
   - Previous review: for round 2, the round 1 review file.
   - Output: the review file path. For round 2, use the round 1 file.
5. Remove secrets and personal data from the request (INV-003).
6. Show the owner the line for the reviewer CLI, in a code block: `<request file path> を処理して` (in the language of the owner). Say which CLI to use.

## Process a request (reviewer CLI)

1. Read the request file. Read the target and the context.
2. Write the review file from `harness/templates/review.md` with the rules for the reviewer in `harness/ROUTING.md`.
3. Set `status: done` in the request file. Do not edit the target.
