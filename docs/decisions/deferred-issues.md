# Deferred issues

Issues that the owner decided to think about later, each with the event that brings it back. The format and the states: [../../harness/REGISTERS.md](../../harness/REGISTERS.md) ("Deferred issues").

## Issues

### D-1: The lifecycle has not run from start to end on a real application
- Status: deferred
- Found: 2026-12-08, harness build (`harness/work/20261208-harness-build.md`)
- Content: The self-test proves the scripts and hooks. Nobody has used the phase skills (Discover to Release) on a real application yet. The text of the skills can have gaps that only real use shows.
- Reason to wait: Only a real application can show these gaps.
- Revisit when: The first application made with `scripts/new-app` completes its S0 slice, and again at its first release.
- Risk if ignored: The phase skills stay unproven, and each application finds the same gaps alone.
- Decided by: human:matsuhiro, 2026-12-08

### D-2: Hooks work only in Claude Code
- Status: deferred
- Found: 2026-12-08, harness build
- Content: The hooks (Stop gate, guard, fast checks) are set in `.claude/settings.json`. Other agent CLIs read `AGENTS.md` and `.agents/skills/` but get no automatic block. CI (`harness-verify.yml`) still runs `scripts/verify`.
- Reason to wait: Claude Code is the main author tool of the owner.
- Revisit when: The owner uses a different CLI as the main author tool of an application.
- Risk if ignored: In a different CLI, INV-001, INV-005, and the fast checks become level 1 until CI.
- Decided by: human:matsuhiro, 2026-12-24 (first gardening, `harness/work/20261224-first-gardening.md`)

### D-3: No check of the English style of the harness text
- Status: deferred
- Found: 2026-12-08, harness build
- Content: VC-3 selects English in the STE style. The STE plugin of the owner reports findings when a file is written, but `scripts/harness-check` does not check the style, and many sentences are longer than the STE limits.
- Reason to wait: Long sentences have not caused a wrong action yet. A style check can give many false results.
- Revisit when: A retrospective finds that an agent misread a harness rule because of its wording.
- Risk if ignored: Some rules are harder to follow than necessary.
- Decided by: human:matsuhiro, 2026-12-24 (first gardening, `harness/work/20261224-first-gardening.md`)

### D-4: Windows is not supported
- Status: deferred
- Found: 2026-12-08, harness build
- Content: `scripts/verify` is bash, the hooks call `python3`, and `.claude/skills` is a symlink.
- Reason to wait: The owner works on macOS.
- Revisit when: An application must be developed on Windows.
- Risk if ignored: The harness does not start on Windows.
- Decided by: human:matsuhiro, 2026-12-24 (first gardening, `harness/work/20261224-first-gardening.md`)

### D-5: The effect of harness version 1.1.0 on quality is not measured
- Status: deferred
- Found: 2026-12-24, `harness/work/20261224-unhobble-harness.md`
- Content: The comparison of versions 1.0.0 and 1.1.0 had few runs and easy tasks that all passed. It shows the cost, not the quality. The feature task cost approximately 5% more tokens. Nobody measured if fewer independent reviews let more defects through.
- Reason to wait: Real work gives better evidence than more small test tasks.
- Revisit when: The owner corrects the result of direct work, a defect appears in a change that got no independent review, or the first application at version 1.1.0 completes its S0 slice.
- Risk if ignored: Defects that the removed reviews could find stay hidden.
- Decided by: human:matsuhiro, 2026-12-24

### D-6: No check finds old content in the illustrated architecture guide
- Status: deferred
- Found: 2026-12-24, `harness/work/20261224-architecture-guide.md`
- Content: `docs/architecture-guide.html` describes version 1.3.1. `scripts/harness-check` (`stale`) reads only the concepts in `docs/knowledge/`, so it gives no warning when the hooks or the scripts change.
- Reason to wait: The guide is correct now. It names its version, and `docs/index.md` says that the rules and the code are correct first.
- Revisit when: `harness/VERSION` changes to 1.4.0 or higher, or a change adds or removes a hook, a skill, or a lifecycle phase.
- Risk if ignored: The owner reads an explanation that does not agree with the code.
- Decided by: human:matsuhiro, 2026-12-24, and again on 2026-12-30 ("今直す")
- History: the condition of version 1.2.0 occurred on 2026-12-30. The guide was compared with version 1.2.1 and corrected: only the version and the date were old, because no hook, script, manifest entry, or skill count changed after version 1.1.1. The condition of version 1.3.0 occurred on the same day. The guide now names the hook tests and tells which folder the hooks examine in a worktree.
