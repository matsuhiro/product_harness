---
name: harness-sync
description: Use this skill to move harness improvements between the template repository and an application repository - to pull a newer template version into an application (scripts/harness-sync), to send a generic learning from an application upstream as a proposal, or, in the template repository, to take in the upstream proposals of applications.
---

# harness-sync

The template repository is the one source of the core harness files (`harness/manifest.txt`). Applications get its improvements. The template gets the generic learnings of the applications. Nothing moves without the owner's approval.

## Pull a template update (in an application)

1. Use `work-start` with `kind: harness`.
2. Run `scripts/harness-sync --check`. The template path is in `harness/template.local.json` (not in git). If it is missing, give `--from <template path>`. The output lists the core files, the core blocks, and the settings that differ.
3. Read the diff of each file (`scripts/harness-sync --from <path> --diff`). If an application file has a local change that the template does not have, do not lose it: propose it upstream first (below), or keep it in a project file (project invariants, `harness/app-checks.txt`, `harness/fast-checks.txt`, a project skill).
4. Show the owner the list of changes and the template's CHANGELOG rows since the current version. After the owner's approval, run `scripts/harness-sync --from <path> --apply`. It never changes the project files and the project sections.
   - `conflict`, `block-missing`, `criteria-conflict`: the sync does not change these. Merge each one by hand, then run `--apply` again. The version in `harness/template.json` changes only when none stays.
   - `criteria`: new generic judgment criteria come with `Status: candidate`. Ask the owner to adopt or reject each one (INV-007, JC-8).
5. Changes to `.claude/settings.json` and `harness/hooks/` need the owner's approval (INV-008).
6. Use `verify`. Add a row to `harness/CHANGELOG.md` with the old and the new template version.

## Send a learning upstream (in an application)

Do this when the owner accepted a learning or a criterion with `Scope: generic` (`retro` step 7).

1. Copy `harness/templates/upstream.md` to `harness/upstream/<YYYYMMDD>-<slug>.md`.
2. Write the problem, the evidence (with the work item and the retrospective), the accepted change in this application, the proposed change to the template, and the owner's words.
3. Remove project details that other applications do not need: names of customers, personal data, secrets (INV-003).
4. Tell the owner the file path. The owner takes it to the template repository.

## Take in upstream proposals (in the template repository)

1. Use `work-start` with `kind: harness`. Read the proposal files that the owner names (in `harness/upstream/` of each application). Before you write a record, check if this repository is public and if each source application is private (`gh repo view --json visibility`). If you cannot check the application, treat it as private.
2. For each proposal, check that the lesson is general, that the evidence is from primary information, and that it does not conflict with a current rule (PRINCIPLES §2).
3. Propose the change to the owner. After the approval, change the core files of the template.
4. Increase `harness/VERSION`: the third number for a correction, the second for a new item or a stronger rule, the first for a change that needs work in each application. Add a row to `harness/CHANGELOG.md` that names the source application and the proposal. If this repository is public and the application is private, do not write the name or the details of the application in a file, a commit message, or a pull request: write "a private application" and the date of the proposal.
5. Add a row to `harness/learnings/promotion-log.md`. Do not edit the application repository from this session unless the owner asks.
