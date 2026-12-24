# Work cycle

This file is the only definition of the states of a work item, their transitions, and the size of the work. Other files refer to it.

- The steps of the cycle: "How to work" in `AGENTS.md`.
- The kinds of work and the phases of an application: `harness/LIFECYCLE.md`.
- The rules: INV-002, INV-006, and INV-007 in `harness/INVARIANTS.md`.

## Direct work

A change is direct work when all of these are true:

- It corrects or adjusts something that exists, and the request makes the correct result clear. A new capability, a change of the format of stored data, or a change that breaks an interface is a work item, also when the request is clear and the change is short.
- One or two files change (tests and corrected concepts in `docs/knowledge/` do not count).
- The change is easy to reverse, and it does not touch the core value, a requirement, or an approved artifact.
- It needs no approval (INV-008) and no independent review (PRINCIPLES §8).
- It does not change the harness or a control: `harness/`, `.claude/`, a skill, `AGENTS.md`, the template scripts in `scripts/`, the CI workflow, or a register in `docs/decisions/`. It does not remove or weaken a test or a check.

To decide this, read `harness/INVARIANTS.md` and, in `docs/product/brief.md`, the core value and the approval list.

Do the change with a test when code changes, and make sure that `scripts/verify` exits with 0. If a concept in `docs/knowledge/` lists the changed file in `sources`, correct it in the same change (`verify` skill, "Knowledge"). Then report in a few sentences: what changed, how you know that it works, and what you did not verify. Do not make a work file, a demonstration, or a retrospective.

If a condition stops being true during the work, or the owner corrects the result, make a work item. Then the correction gets into the retrospective and the metrics.

Reason: the records of a work item are useful when there is a decision, a risk, or a correction to learn from. For a small clear change they cost more than the change.

## Work item

A work item is one file `harness/work/<YYYYMMDD-short-name>.md`, made from `harness/templates/work.md`. The frontmatter has:

| Key | Values |
| --- | --- |
| `id` | The file name without `.md` |
| `title` | One line |
| `kind` | A kind from `harness/LIFECYCLE.md` |
| `status` | `in_progress`, `review`, `done`, `cancelled` |
| `size` | `small`, `normal`, `large` |

## Size

The size sets the detail of the demonstration and the retrospective. PRINCIPLES §8 says when a work item gets an independent review.

| Size | Work | Demonstration | Retrospective |
| --- | --- | --- | --- |
| `small` | One or two files, no approval point, no effect on the core value | Short form | Short form |
| `normal` | All other work | Full form | Full form |
| `large` | A change to a process, to many files, or to the core value | Full form | Full form |

## States and transitions

| From | To | Done by | Condition | Check |
| --- | --- | --- | --- | --- |
| (new) | `in_progress` | `work-start` | The work definition is written. | none |
| `in_progress` | `review` | `demo` | `verify` is successful. Each acceptance criterion is checked (`[x]`) with evidence. The owner got the demonstration. A criterion that changed is recorded in "Decisions". | `harness-check` `cycle` (an unchecked `[ ]` in `review` or `done`) |
| `review` | `in_progress` | the agent | The owner asks for changes. After the changes, `demo` sets `review` again. | none |
| `review` | `done` | `retro` (last step) | The owner's feedback is in "Feedback", and the retrospective file exists. | `harness-check` `cycle`, Stop hook |
| any | `cancelled` | the agent | The owner stops the work. The reason is in "Decisions". | none |

- An item in `review` waits for the owner. The SessionStart hook shows it. `work-start` asks for the feedback one time.
- A short retrospective during the work (after the owner corrected you more than one time) does not change the state.
