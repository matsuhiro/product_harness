---
name: demo
description: Use this skill after verify is successful and before you tell the owner that the work of a work item is complete. It gives a demonstration like a sprint review, asks for the approval of a lifecycle artifact when there is one, asks for feedback, and sets the work item to review.
---

# demo

After the demonstration, the owner must be able to judge the value, the quality, and the completeness of the result without a read of the files (PRINCIPLES §7). A list of changed files does not do that.

## Contents

Write in the language of the owner. Start with the result. Then select the form that shows it most quickly: a screenshot of a UI, a before and after table, a diagram, an example of input and output.

For `size: small`, give the change, the evidence, the open items, and each decision that the owner could want to change, in a few sentences.

For `size: normal` or `large`, the owner needs all of these. The sequence and the form are your decision:

- What is different now for the owner or the users, in the words of the request.
- The status of each acceptance criterion and each explicit request (met, partly met, not met), with the evidence. This part must be complete.
- What is not done, what you could not verify, and the known risks.
- The decisions that you made and that the owner could want to change, with the reason and what is uncertain.

If there is a point where your judgment is uncertain and the owner's answer changes the result, ask about it.

## After the demonstration

1. Write a short version in the "Demo" section of the work file: the goal, the requirement table, and links to the evidence.
2. Set `status: review` in the work file.
3. Ask each decision of the owner as a separate question (JC-8). For a lifecycle artifact, the approval of the artifact is one of these questions. End with one question: is the result OK, or what must change. Say that "OK" is a sufficient answer. Do not say that the cycle is complete (INV-006).
4. When the owner gives feedback, write it in "Feedback", short, with the date.
5. If the owner approved a lifecycle artifact, set `status: approved`, `approved_by: human:<owner id>`, and `approved_at` in its frontmatter (INV-007). The owner id is in `harness/HARNESS.md`.
6. If the owner asks for changes, set `status: in_progress`, do the changes, verify the changed parts again, and demonstrate only those parts.
