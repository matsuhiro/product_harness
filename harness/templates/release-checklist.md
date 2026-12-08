---
artifact: release-checklist
status: draft
approved_by:
approved_at:
---

# Release checklist: {{application name}} {{version}}

<!-- The procedure: the release-check skill. Each item: [x] with evidence, "deferred: D-<n>", or "not applicable: <reason>". -->

## Scope

- [ ] All slices of this release are `done` in `plan.md`.
- [ ] Each promise in `plan.md` exists in the code, or the owner deferred it.
- [ ] Each deferred issue with a release condition is decided by the owner.

## Quality

- [ ] `VERIFY_APP=all scripts/verify` exits with 0.
- [ ] Each NFR target is measured in the target environment, or listed as not verified.
- [ ] The end-to-end tests pass in an environment like production.

## Security and privacy

- [ ] No secrets in the repository (`scripts/harness-check`). Secrets come from the environment.
- [ ] Authentication, authorization, and input validation are tested.
- [ ] The dependency audit of the stack shows no known high-severity problem.
- [ ] The personal data that the application keeps is listed, with the reason and the period.
- [ ] Terms and privacy policy exist if the application has users (approved by the owner).

## Operations

- [ ] Configuration comes from environment variables.
- [ ] Logs and monitoring show errors.
- [ ] Backups exist and a restore was tested.
- [ ] The rollback procedure is written and was tested.

## Approval and record

- [ ] The owner approved the release (INV-008).
- Version: 
- Date: 
- Rollback command: 
