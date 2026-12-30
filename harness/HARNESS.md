# Harness

This file gives data about the harness of this repository. Here the harness is also the product: `scripts/new-app` copies its core files into each application (`docs/knowledge/template-architecture.md`).

## Overview

- Role: the template (`harness/template.json`), version in `harness/VERSION`.
- Owner, and the person who accepts learning candidates and upstream proposals: `human:matsuhiro`
- Agent tools: Claude Code (hooks in `.claude/settings.json`). Other CLIs read `AGENTS.md` and `.agents/skills/`.
- Created: 2026-12-08, from the harness of an earlier project of the owner.

## Model and versions

A model and its harness work as one unit. When the model or a primary tool changes, add a row and do step 8 of `harness-gardening`.

| Date | Main model | Template version | Notes |
| --- | --- | --- | --- |
| 2026-12-08 | Claude Opus 5.5 (`claude-opus-5-5`) | 1.0.0 | First version. |
| 2026-12-24 | Claude Opus 5.6 (`claude-opus-5-6`) | 1.1.0 | Structure removed after the article "Unhobbling agent harnesses". The comparison is in [work/20261224-unhobble-harness.md](work/20261224-unhobble-harness.md). |

## Structure

| Layer | Location | Function |
| --- | --- | --- |
| Guides | `AGENTS.md`, `CLAUDE.md`, `docs/index.md`, `harness/INVARIANTS.md`, `harness/PRINCIPLES.md`, skills in `.agents/skills/` | Entry map, invariants, principles |
| Process | `harness/LIFECYCLE.md`, `harness/WORK-CYCLE.md`, `harness/templates/`, `docs/product/` | Phases, tracks, gates, states of a work item |
| Sensors | `scripts/verify`, `harness/app-checks.txt` (`tests/selftest.py`, `tests/test_hooks.py`), `scripts/harness-check`, Stop and PostToolUse hooks, `reviewer` subagent, CI | Verification. They show only failures. |
| Context and state | `harness/work/`, `harness/retros/`, `harness/state/`, `docs/knowledge/`, `docs/decisions/` | State, decisions, evidence, handoff, current knowledge |
| Boundaries | permissions in `.claude/settings.json`, `harness/hooks/guard_bash.py`, `harness/guard-patterns.txt` | Refuse dangerous operations, ask for approval |
| Loop | `retro`, `harness-gardening`, `distill`, `knowledge-intake`, `harness-sync`, `harness/learnings/`, `harness/state/cycle-metrics.md` | Learn, measure, remove expired items, take in upstream proposals |
| Distribution | `harness/manifest.txt`, `harness/skeleton/`, `scripts/new-app`, `scripts/harness-sync`, `harness/VERSION` | Start applications and keep them current |

## Schedule

| When | What to do | Mechanism |
| --- | --- | --- |
| Start and end of each work item | Work definition, verification, demonstration, retrospective | `work-start`, `verify`, `demo`, `retro` |
| An upstream proposal arrives | Take it in as a `harness` work item, increase the version | `harness-sync` skill |
| Every 14 days | Review of the harness | `harness-gardening` (`harness-check` warns after 14 days) |
| Update of the model or a primary tool | Compare and remove scaffolding | `harness-gardening` step 8 (the SessionStart hook shows a model ID that is not in this file) |

## Open questions

Refer to [state/open-questions.md](state/open-questions.md).
