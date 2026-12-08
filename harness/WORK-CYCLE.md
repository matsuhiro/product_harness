# Work cycle

This file is the only definition of the states of a work item, their transitions, and the size of the work. Other files refer to it.

- The steps of the cycle: "How to work" in `AGENTS.md`.
- The kinds of work and the phases of an application: `harness/LIFECYCLE.md`.
- The rules: INV-002, INV-006, and INV-007 in `harness/INVARIANTS.md`.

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

The size sets the detail of the demonstration and the retrospective.

| Size | Work | Demonstration | Retrospective |
| --- | --- | --- | --- |
| `small` | One or two files, no approval point, no effect on the core value | Short form | Short form |
| `normal` | All other work | Full form | Full form |
| `large` | A change to a process, to many files, or to the core value | Full form | Full form, and a reviewer subagent before the demonstration |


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
