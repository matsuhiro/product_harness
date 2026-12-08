---
name: release-check
description: Use this skill for phase 5 (Release) - before the first public release, before a production deployment, or before any publication of the application. It fills docs/product/release-checklist.md - slices, promises, deferred issues, quality targets, security, privacy, operations, rollback - and asks the owner to approve the release.
---

# release-check

1. Use `work-start` with `kind: release`.
2. Copy `harness/templates/release-checklist.md` to `docs/product/release-checklist.md` (or add a new section for this release).
3. Check each item with evidence. For each item, write `[x]` with the evidence, or `deferred` with a deferred issue ID that the owner set, or `not applicable` with the reason.
   - All slices of this release are `done` in `plan.md`.
   - Each promise in "Promises" of `plan.md` exists in the code, or the owner deferred it (PRINCIPLES §11).
   - Each deferred issue whose "Revisit when" is a release has `Status: revisit`. Ask the owner to decide each one.
   - Each NFR with a target is measured in the target environment, or listed as "not verified" for the owner.
   - Security: no secrets in the repository (`scripts/harness-check`), authentication and authorization, input validation, dependency audit of the stack.
   - Privacy and legal: the personal data that the application keeps, the terms and the privacy policy if it has users, the licenses of dependencies.
   - Operations: configuration by environment variables, logs, monitoring, backups and a tested restore, a rollback procedure.
4. Run `scripts/verify` with `VERIFY_APP=all`.
5. Use `demo`. Show the checklist and the items that are not verified. Ask the owner to approve the release.
6. Only after the owner's approval: deploy or publish (INV-008). Record the version, the date, and the rollback command in the checklist.
