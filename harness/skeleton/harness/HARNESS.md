# Harness

This file gives data about the harness of this repository: the mechanisms that let AI agents work here. Retrospectives and reviews make it better at regular intervals.

## Overview

- Template: product_harness version {{TEMPLATE_VERSION}} (`harness/template.json`)
- Owner, and the person who accepts learning candidates: `human:{{OWNER}}`
- Agent tools: Claude Code (hooks in `.claude/settings.json`). Other CLIs read `AGENTS.md` and `.agents/skills/`.
- Created: {{DATE}}

## Model and versions

A model and its harness work as one unit. When the model or a primary tool changes, add a row and do step 8 of `harness-gardening`.

| Date | Main model | Template version | Notes |
| --- | --- | --- | --- |
| {{DATE}} | (fill in the name and the model ID) | {{TEMPLATE_VERSION}} | Created with scripts/new-app. |

## Structure

| Layer | Location | Function |
| --- | --- | --- |
| Guides | `AGENTS.md`, `CLAUDE.md`, `docs/index.md`, `harness/INVARIANTS.md`, `harness/PRINCIPLES.md`, skills | Entry map, invariants, principles |
| Process | `harness/LIFECYCLE.md`, `harness/WORK-CYCLE.md`, `docs/product/` | Phases, tracks, gates, states of a work item |
| Sensors | `scripts/verify`, `harness/app-checks.txt`, `scripts/harness-check`, Stop and PostToolUse hooks, `reviewer` subagent | Verification. They show only failures. |
| Context and state | `harness/work/`, `harness/retros/`, `harness/state/`, `docs/knowledge/`, `docs/decisions/` | State, decisions, evidence, handoff, current knowledge |
| Boundaries | permissions in `.claude/settings.json`, `harness/hooks/guard_bash.py`, `harness/guard-patterns.txt` | Refuse dangerous operations, ask for approval |
| Loop | `retro`, `harness-gardening`, `distill`, `knowledge-intake`, `harness-sync`, `harness/learnings/`, `harness/state/cycle-metrics.md`, `harness/upstream/` | Learn, measure, remove expired items, exchange learnings with the template |

## Schedule

| When | What to do | Mechanism |
| --- | --- | --- |
| Start and end of each work item | Work definition, verification, demonstration, retrospective | `work-start`, `verify`, `demo`, `retro` |
| End of each lifecycle phase | Merge decisions into the knowledge | `distill` |
| Every 14 days | Review of the harness | `harness-gardening` (`harness-check` warns after 14 days) |
| New template version | Sync the core files | `harness-sync` (gardening step 7) |
| Update of the model or a primary tool | Compare and remove scaffolding | `harness-gardening` step 8 (the SessionStart hook shows a model ID that is not in this file) |

## Open questions

Refer to [state/open-questions.md](state/open-questions.md).
