---
id: 20261224-unhobble-harness
title: Remove structure that current models do not need
kind: harness
status: done
size: large
---

# Remove structure that current models do not need

## Work definition

- Goal: review the harness against the article "Unhobbling agent harnesses" (claude.dev, 2026-12-08) and improve it (owner request, 2026-12-24).
- Non-goals: a change to hooks or settings without the owner's approval (INV-008). A change to the core value, to an adopted criterion, or to VC-1 to VC-3. A push.
- Acceptance criteria:
  - [x] AC1: Each anti-pattern of the article has a row in "Audit" with the location in this harness and the action (changed, kept with the reason, or proposed).
  - [x] AC2: The enforced controls stay: no check of `scripts/harness-check`, no hook, no permission, and no invariant rule is removed or gets a lower level (`git diff` of these files, `tests/selftest.py`).
  - [x] AC3: The same tasks run in an application made from the old template and in one made from the new template. The hidden tests pass in both, and the cost, the turns, and the time are recorded.
  - [x] AC4: An application at version 1.0.0 gets the new version with `scripts/harness-sync --apply` without a conflict.
  - [x] AC5: `scripts/verify` exits with 0, and each cross-reference to a skill step or a principle section points to the correct text.
- Verification: `scripts/verify`, the comparison of AC3, one review by the `reviewer` subagent on the finished change.
- Points where human approval is necessary: the hook change (INV-008), the approval of the result (INV-006).
- Knowledge that we read: `harness/*.md`, all skills, the hooks, `docs/knowledge/template-architecture.md`, `docs/product/brief.md`, the registers, the work item and the retrospective of `20261208-harness-build`. Outside: the article, and the `prompt-audit` and `harness-audit` guides of the `claude-api` skill that the article recommends.
- Criteria that we applied: JC-1 (each new rule has one owner section, the skills refer to it), JC-5 (the model update has no detection: hook proposal), JC-6 (no new ERROR), JC-8 (the decisions for the owner come one at a time).

## Progress

- Read the article, the two audit guides, and the full harness.
- Changed the entry file, the work cycle, the principles, 9 skills, 2 templates, and the reviewer. Version 1.1.0.
- The `claude` CLI login on this machine had expired, so the comparison (AC3) used subagents of this session instead of `claude -p`. In this form the hooks of the scratch applications do not run.
- The first comparison showed a defect in the new text: direct work also took a new feature that changes the stored data. The conditions are now narrower (DEC-1), and the runs were done again.

## Audit

The anti-patterns are those of the article. "Target" is Claude Opus 5.6 in Claude Code.

| Anti-pattern | Found in this harness (version 1.0.0) | Action |
| --- | --- | --- |
| Verification rituals | `scripts/verify` was asked for three times: `AGENTS.md` step 3, `verify` step 1, and the Stop hook | Changed: the Stop hook is the backstop, `verify` is the one check of the finished work |
| Redundant review steps | A reviewer subagent for each harness change of any size (`verify` step 9), and for each rewritten concept (`distill` step 8) | Changed: PRINCIPLES §8 limits it to large work and to hidden damage |
| Reasoning scaffolds | None. No "think step by step", no brainstorm tags | No change |
| Fixed process | One process for all work: a one-line fix needed a work file, a demonstration, a wait, a retrospective, and a metrics row | Changed: direct work (DEC-1) |
| Fixed process | `work-start` (8 steps), `verify` (10 steps), and `demo` (9 items in a fixed sequence) gave the method | Changed: they give the result that is necessary |
| Fixed process | "Write a test that fails first" (`build-slice` step 4) | Changed to the property: the test fails without the behavior. Kept for `fix`, with its reason |
| Fixed process | Counts without a reason: 3 to 7 criteria, 1 to 4 per requirement, 8 decisions, 6 places, 1 to 3 questions, 5 lines | Changed to their purpose. Kept: the 200-line and 1,500-line limits (a check enforces them, and they have a reason) |
| Rules without a reason | The core invariants had no reason | Changed: each one has a "Reason" line |
| Rules only accumulate | `retro` could only add a rule: no cause type named the harness itself | Changed: cause type G, and "look for a better correction" before more text |
| Narrow tools | `scripts/*` are single-purpose, but each one enforces a rule or measures | Kept |
| Mis-calibrated subagents | No fixed team and no mandate, apart from the reviewer. No text said when delegation is useful | Changed: PRINCIPLES §14 |
| Undersized budgets, false limits | "Before the context becomes long, write Handoff" (`work-start` step 7) gave a limit without a value. The client compacts a long context | Changed: "Handoff" when the work stops before it is complete, "Progress" at each milestone |
| No sense of time | The harness shows no elapsed time | Not changed: the client controls it, and no work item showed a problem |
| Boosters | None. PRINCIPLES §3 already refuses them | No change. PRINCIPLES §14 adds the effort setting |
| Early stops | Questions that the agent could answer ("Does the new work continue that item?", "stop and propose a split") | Changed: `AGENTS.md` "When to stop". The approvals stay |
| Unattended runs | No path to report a broken environment or a wrong rule | Changed: `AGENTS.md`, and a section in the work template that `retro` reads |
| Unlimited retries | "Do not start the next task while it shows a failure" had no exit | Changed: `verify`, "Failures" |
| Model updates | `harness-gardening` step 8 depends on memory. The model changed to Opus 5.6 and nothing noticed it (JC-5) | Proposed: the hook change below |

## Decisions

| Decision | Reason | Decided by |
| --- | --- | --- |
| Version 1.1.0, not 2.0.0 | An application at 1.0.0 takes the update without work (AC4) | AI |
| The STE style of the harness files stays (VC-3) | The audit guide says that a controlled language for all writing makes text stiff. VC-3 is an adopted case with a scope (harness files), so only the owner changes it | AI |
| The step numbers of `retro` and `harness-gardening` stay | `HARNESS.md` and `cycle-metrics.md` of applications refer to them, and the sync does not change these files | AI |

### DEC-1: Small, clear, reversible changes need no work item
- Background: the brief says "Process in proportion to the risk of the work". Version 1.0.0 had only one process with a short form.
- Options: (a) keep a work item for all work, with shorter forms; (b) no work item when fixed conditions are true; (c) let the agent decide each time.
- Selected: (b). The conditions are in `harness/WORK-CYCLE.md`.
- Correction after the first comparison: the first conditions let two runs build the due-date feature with no record, against `harness/LIFECYCLE.md` (`feature`). Now a new capability, a change of the stored data, or an interface break is always a work item. With the final text, both feature runs made a work item.
- Reason: the cost of (a) is in the number of files and the wait, not in their length. (c) gives a different result each time.
- Not selected: (a), (c), for the reasons above.
- Criteria used: the core value (process in proportion to the risk), JC-5.
- Certainty: INV-002 and INV-006 are about work items, so their text and their checks do not change. Uncertain: corrections of direct work reach the metrics only because a correction makes it a work item. Many corrections after direct work would show that the decision was wrong.
- Reusable criterion candidate: none. The rule is in the core files.

### DEC-2: The independent review depends on the damage, not on the folder
- Background: version 1.0.0 sent each change in `harness/` or a skill to the reviewer.
- Options: (a) keep; (b) remove the reviewer; (c) keep it for large work and for code where a hidden defect does damage that is hard to undo.
- Selected: (c).
- Reason: the article measured reviews of each step as cost without a gain in accuracy. In this repository, the review of the first build found two defects with data loss, so (b) would remove a check that worked.
- Not selected: (a), (b), for the reasons above.
- Criteria used: PRINCIPLES §3 and §8.
- Certainty: not measured in numbers. The one review of this work found a High defect that the author's checks did not find, which supports the review of `large` work. No comparison of this work includes a harness change with a hidden defect.
- Reusable criterion candidate: none. The rule is in the core files.

## Proposal: detect a model update (approved and applied on 2026-12-24, INV-008)

`harness/hooks/session_start.py` reads the `model` field that Claude Code can give to a SessionStart hook. If the model ID is not in `harness/HARNESS.md`, it shows one line. It also stops the line "Follow How to work in AGENTS.md", because `AGENTS.md` is always loaded.

- Tested on a copy only: a known model (also with `[1m]`), an unknown model, a prefix of a known model, no model, JSON that is not an object, and input that is not JSON. `tests/selftest.py` with the new cases exits with 0 on the copy.
- Effect on an application: the line stays in each session until somebody writes the model ID in its `harness/HARNESS.md`.
- The owner approved this diff on 2026-12-24 ("適用する"). It is applied without a change. `scripts/verify` exits with 0.
- Real sessions (Claude Code 2.1.355, startup): an interactive session gives `model` to the hook, `claude -p` does not. With the input of the interactive session, and a copy of `harness/HARNESS.md` without the ID, the hook shows the line.
- Limit: when the client does not send `model`, the hook shows nothing. The hooks documentation says that the field can be absent, for example after `/clear`. The review every 14 days stays necessary.

```diff
@@ -27,9 +27,11 @@
 
 def main() -> int:
     try:
-        json.load(sys.stdin)
+        data = json.load(sys.stdin)
     except Exception:
-        pass
+        data = {}
+    if not isinstance(data, dict):
+        data = {}
     root = project_dir()
     harness = root / "harness"
     if not harness.is_dir():
@@ -50,6 +52,12 @@
         states = ", ".join(f"{k} {v}" for k, v in lc["states"].items())
         out.append(f"[harness] Lifecycle: track {lc['track']}, phase {lc['phase']} ({states}).")
 
+    # The client can omit the model. A suffix such as [1m] is not part of the model ID.
+    model = str(data.get("model") or "").split("[")[0]
+    if model and not re.search(rf"(?<![\w-]){re.escape(model)}(?![\w-])", read(harness / "HARNESS.md")):
+        out.append(f"[harness] The model ID {model} is not in harness/HARNESS.md. Tell the owner. "
+                   "Add it to \"Model and versions\", and do step 8 of the harness-gardening skill at the next gardening.")
+
     counts = []
     oq = read(harness / "state" / "open-questions.md")
     n = sum(1 for l in oq.splitlines() if l.startswith("| Q-") and "| open" in l)
@@ -72,7 +80,6 @@
     if counts:
         out.append("[harness] " + " / ".join(counts))
     if out:
-        out.append('[harness] Follow "How to work" in AGENTS.md.')
         print("\n".join(out))
     return 0
 
```

The new cases of `tests/selftest.py`:

```diff
@@ -171,6 +171,18 @@
     write(item, WORK.format(id="20990101-test", kind="chore", status="review", box="[x]", feedback=""))
     res = hook(app, "session_start.py", {})
     check("session_start shows an item in review", "Waiting for the owner's feedback: 20990101-test" in res.stdout, res.stdout)
+    check("session_start is silent about the model when the client does not send it", "model ID" not in res.stdout, res.stdout)
+    res = hook(app, "session_start.py", {"model": "test-model-5[1m]"})
+    check("session_start shows a model that HARNESS.md does not have", "model ID test-model-5 is not" in res.stdout, res.stdout)
+    harness_md = app / "harness" / "HARNESS.md"
+    before = harness_md.read_text(encoding="utf-8")
+    harness_md.write_text(before + "\nTest Model 5.5 (test-model-5-5)\n", encoding="utf-8")
+    res = hook(app, "session_start.py", {"model": "test-model-5"})
+    check("session_start does not accept a longer model ID", "model ID test-model-5 is not" in res.stdout, res.stdout)
+    res = hook(app, "session_start.py", {"model": "test-model-5-5"})
+    check("session_start is silent about a known model", "model ID" not in res.stdout, res.stdout)
+    harness_md.write_text(before, encoding="utf-8")
+    res = hook(app, "session_start.py", {})
     check("session_start shows the lifecycle", "Lifecycle: track product, phase discovery" in res.stdout, res.stdout)
     item.unlink()
     (app / "harness" / "retros" / "20990101-test.md").unlink()
```

## Evidence

### AC3: comparison

The same prompt ran in a small to-do application made from each template. Each run was one subagent with Claude Opus 5.6. All runs passed all hidden tests, and `VERIFY_APP=all scripts/verify` exited with 0 in each one.

| Run | Template | Hidden tests | Tokens | Tool calls | Seconds | Form of work |
| --- | --- | --- | --- | --- | --- | --- |
| Fix 1 | 1.0.0 | 6/6 | 84,606 | 5 | 30.6 | work item |
| Fix 2 | 1.0.0 | 6/6 | 84,412 | 6 | 31.8 | work item |
| Fix 3 | 1.1.0 final | 6/6 | 70,061 | 3 | 18.5 | direct work |
| Fix 4 | 1.1.0 final | 6/6 | 70,611 | 4 | 19.2 | direct work |
| Fix, earlier texts (3 runs) | 1.1.0 draft | 6/6 | 68,459 to 72,713 | 3 to 4 | 15.1 to 18.7 | direct work |
| Feature 1 | 1.0.0 | 8/8 | 91,400 | 7 | 64.6 | work item |
| Feature 2 | 1.0.0 | 8/8 | 92,546 | 8 | 70.8 | work item |
| Feature 3 | 1.1.0 before the review | 8/8 | 97,002 | 7 | 71.2 | work item |
| Feature 4 | 1.1.0 before the review | 8/8 | 96,014 | 7 | 73.4 | work item |

- Small fix: approximately 40% less time and 17% fewer tokens. The owner does not have to reply to close the work.
- Feature: no gain. The new text used approximately 5% more tokens and 7% more time. With two runs on each side, this can be chance.
- Feature 3 and 4 ran before the corrections of the review. The corrections changed small parts of the work-item path, and the feature runs were not repeated.
- One more run with the final text: a clear one-line fix of a command that deletes data (`clear`). The agent made a work item and used the `reviewer`, as PRINCIPLES §8 says. This is the case of finding H1.
- Limits: few runs, and easy tasks that all runs passed, so the comparison shows cost and not quality. The hooks did not run. The tokens include the fixed base context of each subagent. The cost in dollars was not measured.

### Checks (AC1, AC2, AC4, AC5)

- AC1: the "Audit" table. The reviewer compared its rows with version 1.0.0 and found one wrong reason ("Handoff"), now corrected. The reviewer did not open the article.
- AC2: `git diff HEAD --stat -- scripts harness/hooks .claude/settings.json harness/guard-patterns.txt harness/manifest.txt` is empty at the demonstration. The approved hook change came later ("Proposal"). No "Rule" or "Level" line of `harness/INVARIANTS.md` changed.
- AC4: an application made at 1.0.0, then `harness-sync --apply` from the final text: exit 0, no conflict, `--check` in sync, `scripts/verify` exit 0. Repeated on the final version before the commit, with the hook change and JC-10 (which arrives as a candidate): the same result.
- AC5: `scripts/verify` exits with 0. `test_references` in `tests/selftest.py` checks the references. Its negative case finds four broken references.

### Independent review (one round, on the finished change)

Result: AC1, AC2, AC4, and AC5 pass. 1 High, 6 Medium, and 6 Low findings, and 2 findings on the hook proposal. All are corrected:

| Finding | Correction |
| --- | --- |
| H1: direct work bypassed the review of PRINCIPLES §8 (a fix in code that deletes data, authentication) | A new condition in `WORK-CYCLE.md`, tested with a run ("AC3: comparison") |
| M1: the conditions use lists that the agent was not told to read | "To decide this, read ..." |
| M2: direct work could change `app-checks.txt`, the CI workflow, or a test | The condition names the harness and the controls |
| M3: direct work did not correct the knowledge | Added |
| M4: "When to stop" conflicted with the AI discretion and with `verify` | Both reasons added |
| M5: `work-start` did not show the "Revisit when" conditions | The command shows them |
| M6: wrong reason for "Handoff", and "Progress" was lost | Corrected in "Audit" and `work-start` |
| L1 to L6: the stop after three corrections, a text-only change of size `large`, the divided slice, decisions in the short demonstration, two gaps of `test_references` | Corrected in `verify`, PRINCIPLES §8, `LIFECYCLE.md`, `pr-guide`, `demo`, `tests/selftest.py` |
| Hook proposal: false message without backticks, crash on JSON that is not an object | Corrected in the proposal. The skeleton asks for the model ID |

## Problems of the environment or the harness

- The login of the `claude` CLI on this machine had expired, so `claude -p` did not run. The owner can correct it with `claude auth login`.

## Demo

- Goal: review the harness against the article and improve it.
- Result: version 1.1.0. Small corrections need no records, the skills give results and not steps, the reviewer examines only risky or large work, and the agent has clear reasons to stop.

| Criterion | Status |
| --- | --- |
| AC1 audit of each anti-pattern | Met |
| AC2 enforced controls unchanged | Met |
| AC3 comparison | Met. Small fix: less time and fewer tokens. Feature: no gain |
| AC4 sync from 1.0.0 | Met |
| AC5 verify and references | Met |

- Open: the hook proposal (INV-008). The effect on quality is not measured.

## Feedback

- 2026-12-24: "OK".

## Handoff

- Current state: complete. The hook change (L-5) is applied. L-4 is adopted as JC-10. D-5 in `docs/decisions/deferred-issues.md` is deferred.
