---
id: 20261224-first-gardening
title: First periodic review of the harness
kind: gardening
status: done
size: normal
---

# First periodic review of the harness

## Work definition

- Goal: do the first periodic review of the harness (`harness-gardening` skill), correct what is stale, and give the owner proposals to decide (owner request, 2026-12-24).
- Non-goals: a rule, check, or hook change that the owner did not approve. A commit or a push.
- Acceptance criteria (each one testable):
  - [x] AC-1: `scripts/harness-check` shows 0 errors and no `stale` or `gardening` warning.
  - [x] AC-2: "Evidence" has a result for each of the steps 1 to 8 of `harness-gardening`, with its source.
  - [x] AC-3: each finding that needs the owner is a proposal with the background, the options, and a recommendation (JC-8). No proposal is applied before the owner's yes.
  - [x] AC-4: `VERIFY_APP=all scripts/verify` exits with 0.
- Verification: `scripts/harness-check` and `VERIFY_APP=all scripts/verify`.
- Points where human approval is necessary: each proposal. A change to `.claude/settings.json` or `harness/hooks/` (INV-008).
- Knowledge that we read: `docs/knowledge/template-architecture.md`, `docs/product/brief.md`, `docs/decisions/deferred-issues.md`, `harness/INVARIANTS.md`, `harness/PRINCIPLES.md`, `harness/REGISTERS.md`.
- Criteria that we applied:
  - JC-4: statements about past work come from `git log` and the record files.
  - JC-5: find each process that has no detection and that nobody used.
  - JC-8: one decision in one question.

## Progress

- 2026-12-24: definition written.
- 2026-12-24: steps 1 to 8 complete. The stale concept has a new `verified` entry. Four decisions wait for the owner ("Proposals").
- 2026-12-24: the owner approved G-1. Applied, then corrected after the independent review ("Evidence"). The diff in G-1 is the proposal, the code has the final version.

## Decisions

| Decision | Reason | Decided by |
| --- | --- | --- |
| G-1: option (a), the hook ignores the blocks of the client. Version 1.1.1 | The one recorded event was false | human:matsuhiro, 2026-12-24 ("修正する") |
| G-2: option (a), D-3 is `deferred`. Only a misread rule brings it back | No misread rule is recorded | human:matsuhiro, 2026-12-24 ("保留にする") |
| G-3: option (a), D-2 is `deferred` with its current condition | Hooks for other CLIs are a non-goal of the brief | human:matsuhiro, 2026-12-24 ("保留にする") |
| G-4: option (a), D-4 is `deferred` with its current condition | The brief names only macOS and Linux | human:matsuhiro, 2026-12-24 ("保留にする") |

## Proposals

The owner decides one at a time (JC-8). G-1 is approved and applied (version 1.1.1). G-2 to G-4 are approved and applied.

### G-1: the correction hook ignores text that the client writes
- Background: `harness/hooks/capture_correction.py` records prompts that can be corrections, and `retro` reads them. The one entry in `harness/events.jsonl` is not a correction. It is the text of the "Create PR" button (`<create-pr-command>`). The hook ignores only three fixed tags.
- Options: (a) ignore each block with a hyphen in its tag name, and keep the owner's text around it; (b) remove the hook; (c) no change.
- Recommendation: (a). It is a small change with a test. (b) removes the only automatic record of corrections.
- Approval: a change in `harness/hooks/` (INV-008). It also needs version 1.1.1 and a row in `harness/CHANGELOG.md`.
- Limit: a hyphenated tag that the owner types (for example a custom HTML element) is also ignored. If the tag is not closed, all the text after it is ignored.

```diff
@@ -35,8 +35,6 @@

-    A subagent hand-back or a background-task notice is not the owner's text.
-    The client adds <system-reminder> blocks to the prompt; remove them.
+    The client and its agents send text in blocks with a hyphen in the tag name, for example
+    <system-reminder>, <task-notification>, <agent-message>, or <create-pr-command>. Remove them.
     """
-    if prompt.lstrip().startswith("<agent-message") or "<task-notification>" in prompt:
-        return ""
-    return re.sub(r"<system-reminder>.*?(?:</system-reminder>|\Z)", "", prompt, flags=re.S).strip()
+    return re.sub(r"<([a-z]+(?:-[a-z]+)+)\b[^>]*>.*?(?:</\1>|\Z)", "", prompt, flags=re.S).strip()

```

```diff
@@ -158,3 +158,6 @@
     hook(app, "capture_correction.py", {"prompt": "Please add a login page."})
+    hook(app, "capture_correction.py", {"prompt": "<create-pr-command>\nDo not pass --draft, no.\n</create-pr-command>"})
     check("capture_correction ignores notices and normal prompts", events.read_text(encoding="utf-8") == before)
+    hook(app, "capture_correction.py", {"prompt": "<create-pr-command>\nCreate it.\n</create-pr-command>\nやり直して"})
+    check("capture_correction keeps the owner's text after a client block", "やり直して" in events.read_text(encoding="utf-8"))

```

### G-2: D-3, no check of the English style
- Background: its condition "at the first gardening" is true now. The STE validator reports findings in 21 of the 22 rule files and skills. At least 57 of them are about sentence length (R5.1, R6.3). The two retrospectives name no rule that an agent misread because of its wording.
- Options: (a) `deferred`, and only a misread rule brings it back; (b) add a check; (c) `dropped`.
- Recommendation: (a). A check would give many warnings with no known effect.

### G-3: D-2, hooks work only in Claude Code
- Options: (a) `deferred` with the current condition; (b) solve it now; (c) `dropped`.
- Recommendation: (a). The brief lists hooks for other CLIs as a non-goal, and CI still runs `scripts/verify`.

### G-4: D-4, Windows is not supported
- Options: (a) `deferred` with the current condition; (b) solve it now; (c) `dropped`.
- Recommendation: (a). The brief names only macOS and Linux.

## Evidence

| Step | Result | Source |
| --- | --- | --- |
| 1 | At the start: 0 errors, 2 warnings (`stale`, `gardening`) | `scripts/harness-check` |
| 2 | No learning candidate, no open question, no `[not yet enforced]` item. No failure occurs in both retrospectives. Corrections went from 1 to 0 in two work items, which is too few for a trend. One recorded event, and it is false (G-1) | `harness/learnings/inbox.md`, `harness/state/`, `harness/INVARIANTS.md`, `harness/retros/`, `harness/events.jsonl` |
| 2 | The cross-CLI review has no request file. It stays: it runs only when the owner asks, so JC-5 (work at intervals) does not apply | `harness/reviews/`, `harness/ROUTING.md` |
| 3 | `template-architecture.md`: since 1.0.0 only two lines of `harness/skeleton/harness/HARNESS.md` changed in its sources. No statement was wrong. Added a `verified` entry | `git diff 0078dfc HEAD` on the four sources |
| 4 | `docs/knowledge/coding-conventions.md` does not exist here. PRINCIPLES §12 agrees with the code: only the standard library, and all checks pass with Python 3.9.6 | the `import` lines of the hooks, scripts, and self-test |
| 5 | No outdated "does not exist yet" statement found in the files read. The README count of 15 skills is correct | `README.md`, `.agents/skills/` |
| 6 | D-1 and D-5: no sign that a condition occurred. No application repository found directly in `~/dev`, other locations not searched. D-2 to D-4 are candidates (G-2 to G-4) | `docs/decisions/deferred-issues.md`, `~/dev/*/harness/template.json` |
| 7 | Not applicable: this repository is the template. No upstream proposal waits here | `scripts/harness-sync --check`, `harness/upstream/` |
| 8 | No model change since the last row (Claude Opus 5.6, 1.1.0) | `harness/HARNESS.md` |

- G-1 on scratch copies: the self-test with the new cases exits with 0 with the new hook, and shows 1 failure with the old hook.
- The last five CI runs are successful (`gh run list`).
- AC-1 and AC-4: refer to "Demo".
- Independent review of G-1 (one round, PRINCIPLES §8: a hook). No High finding. The corrections stay inside the behavior that the owner approved:
  - Low, regression: an agent report that quotes its own closing tag was recorded. The old rule for a prompt that starts with `<agent-message` is back, with a self-test case.
  - Low: the pattern was slow on unusual long input (13.2 s at 300,000 characters), and it did not accept a digit in a tag name. The new pattern needs 0.02 s or less for approximately 500,000 characters on five patterns.
  - Medium, record: this line said that no review was necessary. Corrected.
  - Not verified: the exact text that the client gives to the hook for an agent report.

## Problems of the environment or the harness

- G-1. The event also keeps only the first 500 characters, so the text that matched is not in the record.

## Demo

- Goal: the first periodic review, with proposals for the owner.

| Criterion | Status |
| --- | --- |
| AC-1 no error, no `stale` or `gardening` warning | Met: `scripts/harness-check` |
| AC-2 a result for each step | Met: "Evidence" |
| AC-3 proposals, nothing applied before a yes | Met: G-1 to G-4 approved, then applied |
| AC-4 all checks | Met: `VERIFY_APP=all scripts/verify` exits with 0 |

## Feedback

- 2026-12-24: "OK".
