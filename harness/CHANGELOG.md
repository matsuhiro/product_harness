# Harness changelog

Write each change to the harness here, newest first: new items, stronger or weaker rules, merges, removals. A change to a core file also increases `harness/VERSION`.

| Date | Version | Type | Change | Reason |
| --- | --- | --- | --- | --- |
| 2026-12-08 | 1.0.0 | New | JC-9: a tool that writes into files that a different owner also edits never removes or replaces that owner's content. The version stays 1.0.0 (P-6). | Owner accepted L-2 in the retrospective of `20261208-harness-build`. |
| 2026-12-08 | 1.0.0 | Changed | JC-8 replaces JC-7: one round of critical questions at the start of a large task is permitted when the owner asks for it. References changed from JC-7 to JC-8. The version stays 1.0.0 because no application uses the template yet (P-6). | Owner accepted L-1 in the retrospective of `20261208-harness-build`. |
| 2026-12-08 | 1.0.0 | New | First version of the template, extracted from the harness of an earlier project of the owner: 15 skills, 5 hooks, `scripts/verify`, `scripts/harness-check`, `scripts/diff-summary`, `scripts/new-app`, `scripts/harness-sync`, the lifecycle (6 phases, 2 tracks), the registers, JC-1 to JC-7, and `tests/selftest.py`. Includes the corrections of the first independent review (safe sync with conflicts and `applied_permissions`, CI workflow and `CLAUDE.md` out of the core, `dropped` and `--provisional` checks, wider guard patterns). | Owner request (2026-12-08): a generic application harness from the know-how of an earlier project. Decisions VC-1 to VC-3. |
