---
type: Mechanism
title: Template architecture
description: How the template is divided into core files, core blocks, settings, and skeleton files, and how new-app, harness-sync, and upstream proposals move them.
owner: human:matsuhiro
status: draft
generated: { by: claude-code/2, at: 2026-12-08T09:00:00Z }
verified:
  - { by: claude-code/2, at: 2026-12-08T23:00:00Z, note: updated after the review corrections H1 H2 M1 M8 L2-L5 L11 }
  - { by: claude-code/2, at: 2026-12-24T01:25:21Z, note: compared with the sources at 1.1.0. Only two lines of text in harness/skeleton/harness/HARNESS.md changed. No statement here changes }
stale_after: 2027-06-08T00:00:00Z
sources:
  - id: manifest
    resource: ../../harness/manifest.txt
    title: The manifest of the template files
  - id: new-app
    resource: ../../scripts/new-app
    title: The generator of application repositories
  - id: sync
    resource: ../../scripts/harness-sync
    title: The sync of core files
  - id: skeleton
    resource: ../../harness/skeleton
    title: The first version of the application files
tags: [template, sync]
---

# Template architecture

The template repository is the one source of the core harness. Each file of an application belongs to exactly one of four kinds, and the kind decides who may change it.[^manifest]

| Kind | Example | Owner | How it moves |
| --- | --- | --- | --- |
| core | `harness/PRINCIPLES.md`, `.agents/skills/`, `harness/hooks/`, `scripts/verify` | The template | `new-app` copies it. `harness-sync` replaces it. |
| block | `AGENTS.md`, `CLAUDE.md`, `harness/INVARIANTS.md`, `harness/guard-patterns.txt` | The template owns the text between `harness:core:begin` and `harness:core:end`. The application owns the rest. | `new-app` fills the block. `harness-sync` replaces only the block. |
| settings | `.claude/settings.json` | Shared | `harness-sync` replaces the hooks that point to `harness/hooks/`. It adds only the permission rules that are new in the template and removes the rules that the template removed (`applied_permissions` in `harness/template.json`). A rule that the application removed stays removed. |
| application | records, registers, knowledge, `docs/product/`, `harness/app-checks.txt`, the CI workflow | The application | `new-app` writes the first version from `harness/skeleton/`. Nothing changes it later.[^skeleton] |

## Flows

- New application: `scripts/new-app <folder>` copies the core files, renders the skeleton, fills the core blocks, copies the judgment criteria with `Scope: generic`, writes `harness/template.json` (version, name, owner, applied permission rules) and the git-ignored `harness/template.local.json` (the template path), and runs `git init`. It never overwrites an existing file.[^new-app]
- Template update: in the application, `scripts/harness-sync --check`, then `--diff`, then `--apply` after the owner's approval. A folder entry adds and replaces the template's files and keeps the application's own files (for example a project skill). A `retired` entry removes a path. A missing block file is made from the skeleton. The sync never removes a folder or replaces a file of a different type (for example a real `.claude/skills/` folder): it reports `conflict`. A new generic judgment criterion (JC-1 to JC-99) is added with `Status: candidate`, and the owner decides it. If a conflict stays, the sync writes the other changes but keeps the old version in `harness/template.json`.[^sync]
- Upstream: the `retro` skill finds a learning with `Scope: generic`. After the owner accepts it, the `harness-sync` skill writes `harness/upstream/<date>-<slug>.md`. The template takes it in as a `harness` work item and increases `harness/VERSION`.

## Rules that follow

- In an application, do not edit a core file or a core block. Put project rules in the project section of the block file, in a project skill, or in `harness/app-checks.txt` and `harness/fast-checks.txt`. Propose a generic change upstream.
- In the template, a change to a core file increases `harness/VERSION` and adds a row to `harness/CHANGELOG.md`.
- The skeleton contains only generic text with placeholders. Everything that is the same in all applications is a core file, not a skeleton file, so that it can change later.

[^manifest]: The manifest of the template files
[^skeleton]: The first version of the application files
[^new-app]: The generator of application repositories
[^sync]: The sync of core files
