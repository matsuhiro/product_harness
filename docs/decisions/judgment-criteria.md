# Judgment criteria

Criteria that the owner agreed to (INV-007). The format and the use: [../../harness/REGISTERS.md](../../harness/REGISTERS.md) ("Judgment criteria"). `scripts/new-app` copies the criteria with `Scope: generic` into each new application.

JC-1 to JC-7 came from an earlier project of the owner, where the owner adopted them. The text here is the general form in English. JC-8 replaces JC-7 (2026-12-08).

## Criteria

### JC-1: Write the text of a rule in one place and refer to it by ID
- Status: adopted
- Scope: generic
- Content: Write the text and the reason of a rule only in its owner file. Other files refer to it by ID or file name. A skill gives only the operations of its step.
- Apply when: You write or change a harness rule, a skill, a template, or a procedure document.
- Do not apply when: A document is read alone and cannot work without the operation text (keep the operation, refer to the rule). Quotations in records and demonstrations.
- Background: Copies of a rule in many files start to disagree after the first change. One place with an ID reference keeps one meaning.
- Expected effect: One correction is sufficient, and no copies disagree. `harness-check` (`hduplicate`, `invref`) supports it.
- Decided by: human:matsuhiro, 2026-12-05
- Source: an earlier project of the owner (a retrospective)
- History: none

### JC-2: Run a slow check from a frequent mechanism only when its inputs changed
- Status: adopted
- Scope: generic
- Content: A slow check (about 30 seconds or more) that a frequent mechanism (a hook) calls runs only when its input files changed. Also give a way to always run it (an environment variable).
- Apply when: You add or change a check in `scripts/verify`, `scripts/harness-check`, or `harness/hooks/`.
- Do not apply when: CI (it is the merge gate, so it always runs everything). A check whose input files you cannot name.
- Background: A frequent mechanism (for example a Stop hook) that runs slow checks at each stop makes small tasks wait for checks of files that did not change.
- Expected effect: New checks do not make normal work slow, so nobody hesitates to add a slow check.
- Decided by: human:matsuhiro, 2026-12-05
- Source: an earlier project of the owner (a retrospective)
- History: none

### JC-3: Before you propose a fix for a defect in a widely used mechanism, find the standard solution
- Status: adopted
- Scope: generic
- Content: For a defect in a widely used mechanism (HTTP, browsers, authentication, CSRF, cryptography, databases, frameworks), first find out if the problem is known. Compare with the official specification, guidelines such as OWASP, and widely used implementations. Propose the fix with the sources.
- Apply when: The cause of a defect is in a standard, a browser, or a library outside the application.
- Do not apply when: A defect in a business rule of the application. A small defect with only one possible fix (a typing error).
- Background: An own idea for a defect in a widely used mechanism often misses the known cause. The standard solution is usually documented and tested by many users.
- Expected effect: The first proposal agrees with the standard. The owner does not have to ask for research.
- Decided by: human:matsuhiro, 2026-12-06
- Source: an earlier project of the owner (a retrospective)
- History: none

### JC-4: Before you say that an action occurred or did not occur, check the primary record
- Status: adopted
- Scope: generic
- Content: Before you say that a procedure, a merge, a decision, or a run occurred or did not occur, check the primary record: `git log`, the pull requests, the work file, the CI runs. If you cannot find a record, say that you did not verify it.
- Apply when: You make a statement about past work or the state of the repository, also in an answer to a question.
- Do not apply when: A fact that you already verified in this session. A fact that the owner gave.
- Background: A statement from a guess about a past action can be wrong. Then the owner must ask for the real cause.
- Expected effect: No wrong statements about past work. The owner does not have to ask again.
- Decided by: human:matsuhiro, 2026-12-06
- Source: an earlier project of the owner (a retrospective)
- History: none

### JC-5: Pair a process that people must remember with automatic detection, or retire it
- Status: adopted
- Scope: generic
- Content: When you add or review a process that asks people to fill in, run, or decide something at intervals (a metrics table, a periodic review, a candidate list), pair it with automatic detection (a hook or `harness-check`). If a process has no detection and nobody used it for two cycles or one periodic review, retire it or merge it into a process that runs.
- Apply when: You add a process, a register, or a review route to the harness, or you review the current ones in `harness-gardening`.
- Do not apply when: A one-time migration procedure. A record that a law or a contract requires.
- Background: A process that depends only on memory stops without notice. It stays as dead text until an audit finds it.
- Expected effect: Each process of the harness runs, or it is removed.
- Decided by: human:matsuhiro, 2026-12-06
- Source: an earlier project of the owner (a retrospective)
- History: none

### JC-6: A check of a missing part of a record is a WARN. An ERROR is only for a broken invariant or a wrong result that goes outside
- Status: adopted
- Scope: generic
- Content: A check of a missing part of a record (an empty field, the format, a count) is a WARN. An ERROR stops the work (`scripts/verify`, the Stop hook). Use it only when an invariant is broken or a wrong result goes outside (merge, deployment, publication).
- Apply when: You add a check to `scripts/harness-check` or `scripts/verify`, or you change the level of a check.
- Do not apply when: The owner decided the level of the check. An invariant decides the level (for example the Feedback section of INV-006, the retrospective file of INV-002). The acceptance-criteria check of `cycle` (an unchecked criterion in `review` or `done` is an ERROR): the owner approved this exception.
- Background: An ERROR for a missing part of a record stops the work for a problem that is not urgent.
- Expected effect: The first level of a new check is correct. Small gaps in records do not stop the work.
- Decided by: human:matsuhiro, 2026-12-06
- Source: an earlier project of the owner (a retrospective)
- History: the exception for the `cycle` acceptance-criteria check was added before the import into this template.

### JC-7: Ask the owner one decision in one question, with an explanation
- Status: superseded
- Scope: generic
- Content: When you need a decision of the owner, ask only one decision in one question. Give the background, what each option changes, and a recommendation, so that the question alone is clear. Ask the next one after the answer.
- Apply when: You need the owner's decision on a proposal, a learning or criterion candidate, a deferred issue, a value-core case, or the scope of work.
- Do not apply when: There is only one decision. The owner asked for all questions together.
- Background: Two decisions in one question make the owner ask back. One decision in one question, with an explanation, gets one answer with no question back.
- Expected effect: The owner decides without questions back. No decision gets lost in a combined answer.
- Decided by: human:matsuhiro, 2026-12-07
- Source: an earlier project of the owner (a retrospective)
- History: superseded by JC-8 (2026-12-08, L-1).

### JC-8: Ask the owner one decision in one question, with an explanation. One round of critical questions at the start is permitted on request
- Status: adopted
- Scope: generic
- Content: When you need a decision of the owner, ask only one decision in one question. Give the background, what each option changes, and a recommendation, so that the question alone is clear. Ask the next one after the answer.
- Apply when: You need the owner's decision on a proposal, a learning or criterion candidate, a deferred issue, a value-core case, or the scope of work.
- Do not apply when: There is only one decision. The owner asked for all questions together. The owner asked for only the critical questions at the start of a large task, in one round: ask them together, each with the background, the options, and a recommendation. Use this criterion again for the questions later in the task.
- Background: Two decisions in one question make the owner ask back. One decision in one question, with an explanation, gets one answer with no question back. In product_harness, the owner asked for one round of critical questions at the start. Three questions in one round got three answers with no question back.
- Expected effect: The owner decides without questions back. No decision gets lost in a combined answer. At the start of a large task, the owner decides once and then delegates.
- Decided by: human:matsuhiro, 2026-12-08
- Source: an earlier project of the owner (a retrospective), `harness/retros/20261208-harness-build.md` (L-1)
- History: replaces JC-7 (2026-12-08, L-1).

### JC-9: A tool that writes into files that a different owner also edits never removes or replaces that owner's content
- Status: adopted
- Scope: generic
- Content: If a script, a migration, or a generator writes into files that a different owner (the application, the user, another tool) also edits, it reports a conflict for each difference that it cannot merge. It does not remove or replace that owner's content. Write the "keep" test cases (each kind of owner content in each place that the tool writes) before the "restore" test cases.
- Apply when: A sync, a code generator, a migration, a formatter, or an installer that writes into a repository or a folder that it does not own alone.
- Do not apply when: The tool writes only into files that it owns alone (generated files, build output).
- Background: In product_harness, the first `scripts/harness-sync` removed a real `.claude/skills/` folder, replaced `CLAUDE.md`, and replaced the CI setup of an application. The "restore" tests showed that the sync did its job. They did not show that it did too much.
- Expected effect: No data loss in a sync or a generator. A reviewer finds no High finding of this type.
- Decided by: human:matsuhiro, 2026-12-08
- Source: `harness/retros/20261208-harness-build.md` (L-2)
- History: none.

### JC-10: Before you add a shortcut around a process, list each duty of that process and mark it as kept, moved, or dropped
- Status: adopted
- Scope: generic
- Content: When you add a shortcut or an exception that skips a process, or make a procedure shorter, first list each duty of the old text (reviews, approvals, checks, records, updates). Mark each one as kept, moved, or dropped, with the reason.
- Apply when: You add a short form, an exception, or a bypass to a process, or you rewrite a procedure to make it shorter.
- Do not apply when: A correction of words that does not change what the reader does.
- Background: In product_harness, the first text of direct work skipped the independent review of code that deletes data, the approval lists, and the knowledge update. The author did not see it. Test runs and a reviewer found it.
- Expected effect: A review of a shortcut finds no duty that was dropped without a decision.
- Decided by: human:matsuhiro, 2026-12-24
- Source: `harness/retros/20261224-unhobble-harness.md` (L-4)
- History: none.

### JC-11: Write the acceptance tests from the specification, and commit them alone before the implementation
- Status: adopted
- Scope: generic
- Content: For a feature or a fix, write the tests from the specification and the acceptance criteria first. Commit them alone, before the implementation. On a work branch, this commit can fail, also when a rule of the application says that each commit passes the checks. The implementation commit that follows makes the tests pass.
- Apply when: A feature or a fix that changes the behavior.
- Do not apply when: A change of documents only. A change that keeps the behavior. A condition that an automatic test cannot check (write the manual operation and the reason).
- Background: A test that the author writes while looking at the implementation can repeat its behavior, defects included. A study found that a model that gets the implementation together with the task description finds 13.2% fewer faults on average (arXiv:2607.05139, Finding 1). The criterion is preventive: the source application has no recorded failure of this type.
- Expected effect: The history shows that the tests came before the implementation. The tests find defects that the implementation has.
- Decided by: human:matsuhiro, 2026-12-30
- Source: an upstream proposal of a private application (2026-12-30)
- History: none.

### JC-12: Make and test a protected change in a scratch copy before you ask for approval
- Status: adopted
- Scope: generic
- Content: When a change needs approval before it occurs (INV-008: the settings, the hooks), make the complete change in a scratch copy that nothing uses. Test it there, and do the review of PRINCIPLES §8 there. Then show the owner the difference, the results, and the limits. After the approval, apply exactly that difference, and compare it. If it must change after the approval, ask again.
- Apply when: A change of `.claude/settings.json`, `harness/hooks/`, or a different file that a control of the application protects.
- Do not apply when: A `git push`, a deployment, or a message: a scratch copy cannot show their effect. A change of one line that the owner gave word by word.
- Background: If the owner approves an untested change, each correction after the test needs a new approval, or it goes in without one.
- Expected effect: One approval for each protected change. The owner approves the text that goes in.
- Decided by: human:matsuhiro, 2026-12-30
- Source: `harness/retros/20261230-hooks-and-commits.md` (L-7)
- History: none.
