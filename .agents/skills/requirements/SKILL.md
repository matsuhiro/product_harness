---
name: requirements
description: Use this skill for phase 2 (Specify) of an application on the product track, or for a feature after the first release. It writes docs/product/requirements.md from the approved brief - requirements with IDs, testable acceptance criteria, the relevant non-functional requirements, the scope limits, and the provisional decisions - then gets the owner's approval.
---

# requirements

1. Use `work-start` with `kind: requirements` (or `feature` for a change after the first release). The brief must be approved (INV-009).
2. Read `docs/product/brief.md`, `docs/decisions/value-core-cases.md`, and the related knowledge.
3. Copy `harness/templates/requirements.md` to `docs/product/requirements.md` (for a feature, add to the existing file and use new IDs).
4. Write the functional requirements:
   - One requirement `FR-<n>` for each capability that a user needs. Write who does what and why, and the item of the core value that it serves.
   - Each requirement has acceptance criteria `AC-<n>.<m>`. If it needs many, it is probably more than one requirement. Each criterion gives an input or an action and a result that a test can check.
5. Write only the non-functional requirements `NFR-<n>` that this application needs: performance, availability, security, privacy, accessibility, compatibility. Give a number and a method of measurement for each one, or mark it "not verified until release".
6. Write "Out of scope": what this version does not do. Use the non-goals of the brief.
7. For each decision that the AI discretion covers, decide and write a provisional decision `P-<n>` (`harness/REGISTERS.md`). Ask the owner only about the core value or about a decision that the team cannot reverse. Check the value-core cases first (PRINCIPLES §6).
8. Make sure that each item of the core value has at least one requirement, and each requirement serves the core value or a constraint. Write the gaps in the demonstration.
9. Keep the file at 200 lines or less. If it becomes longer, split it by area (`requirements-<area>.md`) and keep the IDs unique.
10. Use `verify`, then `demo`. The demonstration asks the owner to approve the requirements.

Do not copy details of the brief. Refer to its sections.
