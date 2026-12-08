---
name: demo
description: Use this skill after verify is successful and before you tell the owner that the work is complete. It gives a demonstration like a sprint review (goal, result, before and after, requirements, verification, value, open items, decisions), asks for the approval of a lifecycle artifact when there is one, asks for feedback, and sets the work item to review.
---

# demo

A list of changed files is not a demonstration (PRINCIPLES §7).

## Scale

- `size: small`: the short form. The goal, the change, the evidence, and the open items in 5 lines or fewer. Add an important decision if there is one.
- `size: normal` or `large`: the full form.

## Full form

Write in the language of the owner. Give these items in this sequence:

1. **Goal**: in one or two sentences, with the words of the owner's request.
2. **Result**: what you made, changed, or improved.
3. **Before and after**: what is different for the owner or the users. Use a table or a diagram.
4. **Requirements**: one row for each acceptance criterion and each explicit request. Give the status (met, partly met, not met) and the evidence.
5. **Verification**: the command or the operation, and the important part of its output.
6. **Value**: what the owner or the project gets.
7. **Open items**: what is not done, what you could not verify, the known risks.
8. **Important decisions**: for each decision in the work file, the choice, the reason, and the uncertainty.
9. **Questions**: 1 to 3 questions about the points where your judgment is least certain.

Show the evidence that helps the owner most quickly: a screenshot of a UI, a diagram, a before and after table, an example of input and output, or test results. If a diagram does not show more than the text, do not use it.

## After the demonstration

1. Write a short version in the "Demo" section of the work file: the goal, the requirement table, and links to the evidence.
2. Set `status: review` in the work file.
3. Ask each decision of the owner as a separate question (JC-8). For a lifecycle artifact, the approval of the artifact is one of these questions. End with one question: is the result OK, or what must change. Say that "OK" is a sufficient answer. Do not say that the cycle is complete (INV-006).
4. When the owner gives feedback, write it in "Feedback", short, with the date.
5. If the owner approved a lifecycle artifact, set `status: approved`, `approved_by: human:<owner id>`, and `approved_at` in its frontmatter (INV-007). The owner id is in `harness/HARNESS.md`.
6. If the owner asks for changes, set `status: in_progress`, do the changes, use `verify` again, and give a new demonstration of only the changed parts.
