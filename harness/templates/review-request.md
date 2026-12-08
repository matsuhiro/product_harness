---
status: open
reviewer: {{codex | claude | other}}
author: {{claude | codex | other}}
round: {{1 | 2}}
created: {{YYYY-MM-DD}}
---

# Review request: {{target}}

- Target: {{files or folder, or a diff range such as `git diff main...HEAD`}}
- Context: {{work file, requirements, design}}. Also `docs/product/brief.md` and `docs/decisions/value-core-cases.md`.
- Points to examine first: {{specific risks, or "none"}}
- Previous review: {{path of the round 1 review file, or "none"}}
- Output: harness/reviews/{{YYYYMMDD}}-{{target}}-{{reviewer}}.md
- Rules: the rules for the reviewer in `harness/ROUTING.md`.
