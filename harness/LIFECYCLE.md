# Application lifecycle

This file is the only definition of the phases of an application, the tracks, the kinds of work, and the gates. Each phase is done as one or more work items (`harness/WORK-CYCLE.md`). The gate of a phase is the owner's feedback on the demonstration of its work item (INV-006). No separate gate mechanism exists.

## Phases

| # | Phase | Kind | Skill | Output | Gate |
| --- | --- | --- | --- | --- | --- |
| 1 | Discover | `discovery` | `product-discovery` | `docs/product/brief.md`: the problem, the users, the core value, the AI discretion, the track, the approval list | The owner approves the brief |
| 2 | Specify | `requirements` | `requirements` | `docs/product/requirements.md`: requirements with IDs and testable acceptance criteria, provisional decisions | The owner approves the requirements |
| 3 | Design | `design` | `architecture-design` | `docs/knowledge/architecture.md` and other concepts, ADRs in `docs/decisions/`, `docs/product/plan.md` (slices) | The owner approves the plan |
| 4 | Build | `slice` | `build-slice` | Code and tests for one slice. The first slice (S0) is the walking skeleton. | The owner accepts the demonstration of each slice |
| 5 | Release | `release` | `release-check` | `docs/product/release-checklist.md` with each item checked or deferred | The owner approves the release (INV-008) |
| 6 | Improve | `feature`, `fix`, `chore` | `work-start` | Changes after the first release | The owner accepts the demonstration |

## Tracks

The `track` in the frontmatter of `docs/product/brief.md` selects the phases.

| Track | Use it for | Phases | Approvals before `slice` work (INV-009) |
| --- | --- | --- | --- |
| `prototype` | A test of an idea, a demo, a tool for one person | 1 (short brief), 3 (only `plan.md` with S0 and the slices), 4 | `brief.md`, `plan.md` |
| `product` | An application that other people use, or that holds data or money | 1 to 6 | `brief.md`, `requirements.md`, `plan.md` |

If the brief has no track, use `product`. To change the track, the owner approves a new version of the brief.

## Kinds of work

| Kind | Use it for | Special rule |
| --- | --- | --- |
| `discovery`, `requirements`, `design`, `slice`, `release` | The phases above | The phase skill gives the steps. |
| `feature` | A new or changed behavior after the first release | Add or change the requirements (new IDs) and the slices in `plan.md` first. Then build as `slice` work. |
| `fix` | A defect | First write a test that fails because of the defect: it shows that you found the real cause. Then correct the code. A small, clear defect can be direct work (`harness/WORK-CYCLE.md`). |
| `chore` | A refactor, an update of a dependency, documents | The behavior does not change. The tests do not change, or they only change their form. |
| `harness` | A change to the harness itself | Write the change in `harness/CHANGELOG.md`. PRINCIPLES §8 says when it gets an independent review. |
| `gardening` | The periodic review of the harness | The `harness-gardening` skill. `harness-check` (`gardening`) counts only these items. |

## Lifecycle artifacts

Each file in `docs/product/` has this frontmatter. The templates are in `harness/templates/`.

```yaml
---
artifact: brief            # brief | requirements | plan | release-checklist
status: draft              # draft | approved | superseded
approved_by:               # human:<id> of the owner, set only after the owner approved
approved_at:               # YYYY-MM-DD
---
```

- The `demo` skill asks the owner to approve the artifact. Only after the owner says yes, it sets `status: approved`, `approved_by`, and `approved_at` (INV-007).
- A change to an approved artifact sets `status: draft` again, until the owner approves the new version. These changes keep the status. Record them in the work file:
  - a small correction that does not change a decision (a typing error, a link),
  - progress in `plan.md`: the `Status` and `Work item` columns of the slices table, and new rows in "Promises".
- Each artifact has 200 lines or less. If it becomes longer, use the `distill` skill or split it by area.

## Rules for the Build phase

- One slice is one work item and one pull request (PRINCIPLES §9). `scripts/diff-summary` warns when code and tests are over the limit. Then divide the slice into more than one pull request (`build-slice` step 5).
- S0, the walking skeleton, makes the smallest end-to-end path: build, one test, lint, start, and CI. It writes the real commands into `harness/app-checks.txt`, so `scripts/verify` runs them.
- Each acceptance criterion of a slice has an automated test, or the work file says why not and gives the manual operation.
- If the slice changes a behavior, it corrects the related knowledge in the same pull request (`verify` skill, "Knowledge").
- If the slice gives an item to a later slice, add it to "Promises" in `plan.md` (PRINCIPLES §11).
