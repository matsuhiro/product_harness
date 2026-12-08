---
name: pr-guide
description: Use this skill before you propose or open a pull request, or when the owner asks for a review guide of a change. It measures the size of the change by kind with scripts/diff-summary and writes a guide that shows a person where to look - the AI decisions to judge, the risky line ranges, the tests of each acceptance criterion, and the items that are not verified.
---

# pr-guide

A person cannot review a large change line by line. The guide shows the decisions and the risky code (PRINCIPLES §9).

1. Find the base: usually `git merge-base origin/main HEAD` (or `main`). The head is the working tree.
2. Run `scripts/diff-summary <base>`. Do not copy its numbers by hand: paste its output. If a generated file is counted as code, add its path to `scripts/diff-summary` patterns through an upstream proposal, and mark it `linguist-generated` in `.gitattributes` so that the review tool folds it.
3. If it says that code and tests are over the limit, tell the owner. Propose a split: one pull request for the design and records, one or more for the code.
4. Write the guide in the language of the owner:
   - **Summary**: what changes for the user, in 3 lines or fewer.
   - **Size**: the output of `scripts/diff-summary`.
   - **Acceptance criteria and tests**: one row for each criterion, with the test file and the test name.
   - **Decisions to judge**: 8 or fewer AI decisions from the work file and the provisional decisions (`P-<n>`). Each one has what, why, and where.
   - **Risky places**: 6 or fewer line ranges, the most dangerous first. Read each range with `sed -n '<a>,<b>p' <file>` before you write it. Give what to check.
   - **Not verified**: what no test or check covers.
5. Put the guide at the top of the pull request body, or show it to the owner.

Pushing a branch and opening a pull request need the owner's approval (INV-008).
