---
name: build-slice
description: Use this skill for phase 4 (Build) - to build the next slice of docs/product/plan.md, including S0, the walking skeleton. It gives each acceptance criterion a test, keeps the change reviewable, updates the knowledge and the promises, and prepares the pull request.
---

# build-slice

1. Find the next slice in `docs/product/plan.md` with `Status: pending`. If the owner names a slice, use that one.
2. Use `work-start` with `kind: slice`. Copy the acceptance criteria of the slice's requirements into the work definition. The plan must be approved (INV-009).
3. For S0 (walking skeleton):
   - Make the project structure, the build, one test, the linter, the formatter, the type check, and the start command.
   - Write the real commands in `harness/app-checks.txt`. Run `scripts/verify` and make sure that it runs them.
   - Make CI run `scripts/verify` with `VERIFY_APP=all` (`.github/workflows/harness-verify.yml` gives the base. The application owns this file: harness-sync does not change it). Add the setup steps that the stack needs.
   - Write `docs/knowledge/coding-conventions.md` from the configuration that you made.
4. Each acceptance criterion gets an automated test that fails without the behavior. A test that never failed can pass for the wrong reason. Write the acceptance tests from the specification and commit them before the implementation (JC-11). For a large slice or important logic, write them in a context that does not have the implementation. If a criterion cannot have an automated test, write the manual operation in the work file and the reason.
5. Keep the change reviewable (PRINCIPLES §9). `scripts/diff-summary` shows the size. If code and tests go over the limit, divide the slice into more than one pull request and tell the owner how.
6. Follow `docs/knowledge/architecture.md` and `docs/knowledge/coding-conventions.md`. If the code must break a rule, write an ADR or propose a correction of the rule. Do not break it silently.
7. Use `verify`. It also corrects the knowledge and records the promises.
8. Use `pr-guide` before you propose a pull request. Pushing and opening the pull request need the owner's approval (INV-008).
9. Use `demo`. Show the result as a user sees it (a screenshot, a command and its output).
10. After the owner accepts the slice, set `Status: done` for the slice in `plan.md`.
