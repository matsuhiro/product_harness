# Harness principles

This file gives the principles of the harness and the reasons for them. Skills and other harness files refer to a section here by its number (for example "PRINCIPLES §4"). They do not repeat the text.

The principles come from the operation of an earlier harness of the owner. Each section gives the lesson in its general form.

## §1 A map, not an encyclopedia

- The always-loaded files (`AGENTS.md`, `CLAUDE.md`, and rules without `paths`) have 200 lines or less in total. `scripts/harness-check` (`budget`) enforces this.
- Put details in `docs/`, in `harness/`, or in skills. The always-loaded files give pointers.
- Make a mechanism only for a real failure or a clear requirement. Write its reason in `harness/CHANGELOG.md`.

## §2 One rule in one place

- The text and the reason of a rule live in one owner file. Other files refer to its ID (INV, JC, VC, D, Q, L, a section number) or to the file name (JC-1).
- A skill gives only the operations of its step. It refers to the rule.
- `scripts/harness-check` finds a long sentence in two harness rule files (`hduplicate`) and an INV ID that does not exist (`invref`).

## §3 Deterministic enforcement first

- A rule that nobody may break gets a hook, a permission, a test, or a check. Strong words ("ALWAYS", "CRITICAL") do not replace a mechanism.
- The enforcement levels are defined in `harness/INVARIANTS.md`. If the same violation occurs a second time, propose a level that is one step higher.
- Removal is also an improvement. §14 says what to remove and how to measure it.

## §4 Design of a check

- Before you select the level of a check, write where its output is seen. `scripts/verify` and the Stop hook show only ERROR. The SessionStart summary shows the counts of ERROR and WARN for each check. INFO shows only in the full report.
- Use ERROR only when an invariant is broken or a wrong result goes outside (merge, deployment, publication). A missing part of a record is a WARN (JC-6).
- Before you add a check, run it on the current repository and read each result. Correct the false positives.
- Make the condition of the check true on a scratch copy, and make sure that the check reports it. A check that never fires shows no output. Record one positive and one negative result as evidence.
- A slow check (about 30 seconds or more) that a frequent mechanism (a hook) calls runs only when its input files changed. Give a way to always run it (JC-2).
- A process that needs a person to remember it (a metrics table, a periodic review, a candidate list) gets automatic detection. If it has no detection and nobody used it for two cycles, retire it (JC-5).

## §5 Knowledge is the current state, records are history

- `docs/knowledge/` holds the current rules of the system that the next work would get wrong without them, with their reasons. Correct a concept in place when the system changes.
- Work items, retrospectives, and reviews are records. They do not change when the code changes later.
- If two sources do not agree, the code is correct first, then the knowledge, then the records.
- Do not keep in the knowledge: details that the code or the tests show (give the path), one-time history, behavior of each screen.
- List the code files of a rule in the `sources` of its concept. Then `scripts/harness-check` (`stale`) warns when the code changes after the last verification.
- One concept has 200 lines or less. Split a longer topic.

## §6 The owner decides the core value, the AI decides the rest

- `docs/product/brief.md` gives the core value (what must not change) and the AI discretion.
- The AI discretion of the brief says what the AI decides alone (the default text is in `harness/templates/brief.md`). The AI records each such decision in one line as a provisional decision (`P-<n>`).
- Before you ask the owner about the core value, read `docs/decisions/value-core-cases.md`. If an adopted case answers the question, apply the case and give its ID.
- Ask one decision in one question. Give the background, what each option changes, and a recommendation (JC-8).
- Write all messages to the owner in the language of the owner.

## §7 Show the result, do not list files

- A demonstration lets the owner judge the value, the quality, and the completeness without a read of all files.
- Give a source for each number (command, log, file). Do not present a value that you did not measure as a result.
- Label each statement that is not a fact: estimate, inference, hypothesis, or not verified.

## §8 Independent verification

- The first verification is a deterministic check (a test, `scripts/verify`). The author checks the finished work against the acceptance criteria one time.
- The `reviewer` subagent examines the finished change when the size is `large`, or when a hidden defect does damage that is hard to undo: code that deletes, overwrites, or migrates data, authentication, money, personal data, or code that enforces a rule (hooks, permissions, `scripts/harness-check`, `scripts/harness-sync`). In the first build of this harness, this review found data loss that the tests of the author did not find.
- Do not add a review to each step or to a change of text only that is not `large`. Such a review costs time and tokens, and it finds little that the final check does not find.
- Give the reviewer the acceptance criteria and the diff, not your conclusions. The reviewer must not be the tool or the context that wrote the artifact.
- Run a second round only if the correction of a High finding has no test. After two rounds, the owner decides.
- If a review finding was accepted, the behavior keeps a destination: an acceptance criterion, a test, or a later slice with its ID.

## §9 Changes that a person can review

- One slice of work goes in one pull request. Code and tests together have about 1,500 changed lines or less (`scripts/diff-summary`). A larger change is split into a design pull request and code pull requests.
- Generated files, lockfiles, and records are counted separately. A person reviews the decisions and the risky code, not every line.
- The review guide of a pull request (`pr-guide` skill) shows the AI decisions to judge, the risky line ranges, and the items that are not verified.

## §10 Facts before statements

- Before you say that an action occurred or did not occur, check the primary record: `git log`, the pull requests, the work file, or the CI runs (JC-4).
- Before you propose a fix for a defect in a widely used mechanism (HTTP, browsers, authentication, cryptography, databases, frameworks), find the standard solution and compare (JC-3).
- After a milestone (the first code, the first deployment), search the documents for statements that say that it does not exist yet. Correct them.

## §11 Promises to later work

- A record that gives an item to a later slice or a later phase ("in a later slice") is a promise. Add it to the "Promises" list of `docs/product/plan.md`.
- Before a release, check each promise against the code. Build it or record it as a deferred issue with the owner.

## §12 Hooks and scripts

- Hooks and scripts use only the Python 3 standard library (3.9 or later) and bash. A hook shows nothing on success.
- To test a hook change, copy the repository to a scratch folder. Run the old and the new version with `CLAUDE_PROJECT_DIR` set to the copy, and compare the outputs.
- Never write a fake state into the real repository to test a hook.

## §13 Revisions with outside input

- When you revise a document with input from a different source (a review, a different proposal, a merge), make a table of the old items: kept, changed, or removed, with the reason. Show the removed items to the owner.

## §14 Structure is a guess about a model

Each instruction, step, and review in a harness assumes that the model does not do something well without it. A newer model can make the assumption wrong. Then the structure costs time and tokens, and it can make the result worse. (Source: "Unhobbling agent harnesses", https://claude.dev/blog/unhobbling-agent-harnesses/, 2026-12-08.)

- Give the goal, the reason, and the completion criteria. Give a sequence of steps only when the order or the completeness matters (an approval before a deployment, a release checklist, a file format that a check reads).
- For each rule that you keep, say when it applies and why. An agent that knows the reason decides correctly in a case that the rule does not name.
- Do not ask for more care, more thought, or a second check in general words. If the work is not deep enough, increase the effort setting of the client before you add text.
- Say when a subagent is useful, not that one is necessary: for independent parts that are large enough to repay a new context, for example a search through many files. Divide the work by the context that each part needs, not by job titles. For a few reads or edits, work directly.
- Prefer general tools (the shell, git, files). Add a script only when it enforces a rule or when a measurement shows that it helps.
- State a limit of time, tokens, or size only when it is real, and give its value. The client compacts a long context, so a long context is not a reason to stop.
- When the model or a primary tool changes, look for structure to remove (`harness-gardening` step 8). Measure the cost and the result on the same tasks before and after. Enforced limits and approvals (hooks, permissions, INV-008) are not scaffolding: they stay.
