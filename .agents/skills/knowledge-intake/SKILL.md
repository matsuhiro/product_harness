---
name: knowledge-intake
description: Use this skill when you add new knowledge from documents, meeting notes, research, or an interview with the owner or an expert, or when you add a new concept to docs/knowledge/. It keeps the primary source and writes only the reusable parts as an OKF concept with metadata.
---

# knowledge-intake

The goal is not more text. The goal is fast access to correct information when the work needs it (PRINCIPLES §5).

1. Find the primary source.
   - For a document, put a copy in `docs/sources/<topic>/` or write its location.
   - For a person, interview. Example questions: "In this area, what mistake does a new person make first?", "What is this part not responsible for?", "Who decides, and who does the work?", "Do people use different names for the same thing?"
2. Select only the parts that are useful again. Do not add one-time history.
3. Copy `harness/templates/knowledge-concept.md` to `docs/knowledge/<concept>.md`. Complete the frontmatter:
   - `type`, `title`, `description` (one sentence), `owner` (`human:<id>` or `team:<id>`), `status: draft`.
   - `generated`: your actor (`<tool>/<version>`, for example `claude-code/2`) and the current time in UTC.
   - `sources`: one entry for each source. For a rule of the code, give the code files, so that `scripts/harness-check` warns when they change.
   - Write the primary statement first. Then the reason, the conditions, and the exceptions. Add a footnote for each claim from a source.
4. Compare the new text with the current concepts. If they do not agree, tell the owner. The owner selects the correct text.
5. Add one line to `docs/knowledge/index.md`: `* [<title>](<concept>.md) - <description>`.
6. Add one line to `docs/knowledge/log.md` under the current date: `* **Creation**: <concept>`.
7. A concept becomes `stable` only with a `verified` entry. Only a person who examined it is a `human:` actor.

If you cannot write an owner and a source, keep `status: draft` and tell the owner.
