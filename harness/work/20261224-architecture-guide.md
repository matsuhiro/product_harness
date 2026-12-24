---
id: 20261224-architecture-guide
title: Illustrated architecture guide for the owner
kind: chore
status: done
size: small
---

# Illustrated architecture guide for the owner

## Work definition

- Goal: keep a guide with diagrams in the repository (owner request, 2026-12-24). It tells the owner what this project does, what starts each mechanism, and where each process runs.
- Non-goals: a publication or an upload. A commit or a push. A change to a rule, a hook, or a script. A copy of the guide in the applications that `scripts/new-app` makes.
- Acceptance criteria (each one testable):
  - [x] AC-1: `docs/architecture-guide.html` exists and `docs/index.md` links to it. `scripts/harness-check` shows no `link` error.
  - [x] AC-2: the guide loads nothing from outside. A search for `http`, `src=`, `@import`, and `url(` finds only references inside the page. The browser shows no request to a different host.
  - [x] AC-3: in a browser at a width of 1280 and 390 pixels, no text goes out of its box and the page has no sideways scroll.
  - [x] AC-4: each file path and each skill name in the guide exists in the repository, or the guide says that a process makes it.
  - [x] AC-5: `VERIFY_APP=all scripts/verify` exits with 0.
- Verification: `VERIFY_APP=all scripts/verify` and the browser.
- Points where human approval is necessary: a publication or a push (INV-008). This work does neither.
- Knowledge that we read: `docs/knowledge/template-architecture.md`, `docs/product/brief.md`, `harness/INVARIANTS.md`, `harness/WORK-CYCLE.md`, `harness/LIFECYCLE.md`, `harness/PRINCIPLES.md`, the hooks, and the scripts.
- Criteria that we applied:
  - JC-1: the guide explains and gives file names. The rules stay in their owner files, and the index says so.
  - VC-3: harness files are in English. This guide is a message to the owner, as `README.md` is, so it is in Japanese.

## Progress

- 2026-12-24: definition written.
- 2026-12-24: guide and index row added, criteria checked, demonstration given.
- 2026-12-24: feedback received, [retrospective](../retros/20261224-architecture-guide.md) written, work item closed.

## Decisions

| Decision | Reason | Decided by |
| --- | --- | --- |
| Save the guide in the repository and do not publish it | The owner's words: "リポジトリに保存して 外部には出さず、作業項目を作って docs/ に資料を追加します。" | human:matsuhiro |
| One HTML file with inline SVG, without the script that made the first version | The page is static text. A person or an agent can edit it directly, and no second source can disagree with it. | AI |
| Remove the web fonts and use the fonts of the system | With web fonts, each view sends a request to an outside service. | AI |
| Put the guide in `docs/`, not in `docs/knowledge/` | It is an explanation for a person, not a concept with sources that the next work needs. `template-architecture.md` stays the current knowledge. | AI |

## Evidence

- AC-1: `docs/index.md` has a row that links to `architecture-guide.html`. `scripts/harness-check`: 0 errors, 0 warnings.
- AC-2: the search found only `url(#aw)` and `url(#ap)`, the arrowheads inside the page. The browser listed one request: the page itself, from `127.0.0.1`.
- AC-3: a script compared each text with its box in the 37 groups of the figures, and the timeline, phase, and table cells. It found no overflow at 1280 and 390 pixels. The page width was not larger than the window. On a narrow screen, the wide figures scroll inside their own frame.
- AC-4: a script compared the 33 file and folder names and the 10 skill names with the repository. All exist. Git ignores `harness/events.jsonl`: a hook makes it, and the guide says so.
- AC-5: `VERIFY_APP=all scripts/verify` exits with 0.
- Independent review: none. PRINCIPLES §8 does not name this type of change.

## Problems of the environment or the harness

- `harness/hooks/guard_bash.py` refused a shell command that only wrote the text of the guide. The text contained the name of a refused command. The shell command did not run that operation. The file was then written with the Write tool.

## Demo

- Goal: the owner can see with diagrams what the project does, what starts each mechanism, and where it runs.
- Result: AC-1 to AC-5 are met (see "Evidence"). Nothing was published, committed, or pushed.
- Known risk: the guide describes version 1.1.1. No check gives a warning when the code changes after that.

## Feedback

- 2026-12-24: "OK". The owner asked to do the retrospective and to close the work item, with no commit and no push.

## Handoff
