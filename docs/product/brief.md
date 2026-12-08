---
artifact: brief
status: approved
approved_by: human:matsuhiro
approved_at: 2026-12-08
track: prototype
---

# Brief: product_harness

## Problem and users

- Users: the owner (human:matsuhiro) and the AI agents (Claude Code first, other CLIs that read `AGENTS.md`) that build applications for the owner.
- What they do now: each project builds its harness again. The lessons of one project stay in that project.
- What the template changes: a new application starts with the best current harness in one command, and the lessons of each application come back to the template.

## Core value (what must not change)

- Each application starts with the best current harness, and learnings flow back to the template.
- The owner decides the core value. The agent decides the rest and records it. The owner gives fewer corrections and instructions as the cycles continue.
- Rules that must not break are enforced by mechanisms, not by strong words.
- One owner for each rule. Process in proportion to the risk of the work.
- Nothing moves outside the repository (push, deployment, publication, messages) without the owner.

## Success signals

- A new application has a working harness (`scripts/harness-check` without errors) one minute after `scripts/new-app`.
- In each application, the corrections per work item in `harness/state/cycle-metrics.md` decrease over the first ten work items.
- At least one upstream proposal from an application changes the template in the first two months.

## Non-goals

- A framework with its own runtime, server, or binary. The harness is files, Python 3 standard library scripts, and bash.
- Support for agent CLIs other than Claude Code for hooks. Other CLIs read `AGENTS.md` and the skills only.
- Automatic changes to application repositories from the template.

## Constraints

- Platforms: macOS and Linux, Python 3.9 or later, git, bash.
- Owner time: the owner gives a few decisions at the start and then delegates.

## Approval required

- Changes to `.claude/settings.json` and to `harness/hooks/`.
- `git push`, publication, messages to outside services.
- A new major template version (a change that needs work in each application).

## AI discretion

- If a decision does not touch the core value and the team can reverse it, the AI decides alone. If it is not sure, it selects the simplest option.
- The AI asks the owner only about the core value, about an operation in "Approval required", or about a decision that nobody can reverse.
- The AI records each decision that it made alone as a provisional decision (`P-<n>`) in the work file or the artifact of the phase.

## Open points

- The owner approved this brief on 2026-12-08, in the retrospective of `harness/work/20261208-harness-build.md`.
