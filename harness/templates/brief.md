---
artifact: brief
status: draft
approved_by:
approved_at:
track: {{prototype | product}}
---

# Brief: {{application name}}

<!-- The rules for this file: harness/LIFECYCLE.md. Keep it at 200 lines or less. -->

## Problem and users

- Users: {{who uses the application}}
- What they do now: {{the current way, and what is painful}}
- What the application changes: {{one or two sentences}}

## Core value (what must not change)

<!-- 3 to 7 items. If the application did everything else well but broke one of these, it would be a failure. -->

- {{item}}

## Success signals

- {{a signal that the owner can see, with a number and a date if possible}}

## Non-goals

- {{what the application does not do}}

## Constraints

- Platforms: {{web, iOS, CLI, ...}}
- Deadline and budget: {{...}}
- Laws, regulations, and contracts: {{...}}
- Existing systems: {{...}}

## Approval required

<!-- Operations that need the owner's approval every time (INV-008). -->

- Designs that hold or move money.
- Collection of new kinds of personal data.
- Publication, deployment to production, messages to users.
- Legal text (terms, privacy policy).
- {{other}}

## AI discretion

- If a decision does not touch the core value and the team can reverse it, the AI decides alone. If it is not sure, it selects the simplest option.
- The AI asks the owner only about the core value, about an operation in "Approval required", or about a decision that nobody can reverse.
- The AI records each decision that it made alone as a provisional decision (`P-<n>`) in the artifact of the phase.

## Open points

- {{questions that wait for the owner, or "none"}}
