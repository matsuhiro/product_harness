---
name: architecture-design
description: Use this skill for phase 3 (Design) of an application. It selects the technology stack, writes the architecture and the other design knowledge in docs/knowledge/, records the important design decisions as ADRs, and writes docs/product/plan.md - a walking skeleton (S0) and vertical slices that each fit in one reviewable pull request - then gets the owner's approval.
---

# architecture-design

1. Use `work-start` with `kind: design`. The artifacts that the track needs must be approved (INV-009).
2. Read the brief, the requirements (track `product`), the value-core cases, and the deferred issues.
3. Select the technology stack.
   - If the brief gives constraints or the owner has a preference, use them.
   - If not, select widely used, well-documented technology that fits the constraints and that the agent can test from the command line. Prefer the simplest option that meets the requirements. Research the current versions; do not guess them (JC-3).
   - Write an ADR for each decision with two or more real options: copy `harness/templates/adr.md` to `docs/decisions/adr-<nnn>-<short-name>.md`.
4. Write the design knowledge in `docs/knowledge/` (OKF, `knowledge-intake` step 3). Start with `architecture.md`: the components, the direction of dependencies and its reason, the data and its owner component, the external services, and the deployment. Add `security.md`, `data.md`, or `operations.md` only when the requirements need them. Add `coding-conventions.md` with two parts: the rules that the tools enforce, and the conventions that only people check.
5. Write `docs/product/plan.md` from `harness/templates/plan.md`:
   - S0 walking skeleton: the smallest end-to-end path. It builds, starts, runs one test, runs the linter, and runs in CI. It writes the real commands into `harness/app-checks.txt`.
   - S1 and later: vertical slices. Each slice gives a result that a user can see, lists its requirement IDs, and fits in one pull request (PRINCIPLES §9). Put the slices that reduce the largest risk first.
   - The end-to-end test method for behavior that unit tests do not show (for example a real browser).
   - Provisional decisions `P-<n>`, and an empty "Promises" list.
6. Make sure that each requirement is in a slice, or in "Out of scope", or deferred with the owner.
7. Use `verify`, then `demo`. Show a diagram of the architecture. The demonstration asks the owner to approve the plan.
