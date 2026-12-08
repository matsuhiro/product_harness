---
name: product-discovery
description: Use this skill for phase 1 (Discover) of a new application, or when the owner describes an idea for an application to build. It interviews the owner and writes docs/product/brief.md - the problem, the users, the core value that must not change, the AI discretion, the track, the constraints, and the operations that need approval - then gets the owner's approval.
---

# product-discovery

The brief is the most important file of the application. The core value and the AI discretion let the agent decide most questions alone in later phases (PRINCIPLES §6).

1. Use `work-start` with `kind: discovery`.
2. Read what the owner already gave (the request, files, links). Do not ask what you can find there.
3. Make a first draft of `docs/product/brief.md` from `harness/templates/brief.md`. Fill each section with your best proposal and mark it "proposal".
4. Ask the owner about the sections that only the owner can decide, one topic in one question (JC-8):
   - The core value: what must not change, 3 to 7 items. Ask "If the application did everything else well but broke this, would it be a failure?"
   - The users and the problem: who uses it, what they do now, what is painful.
   - Success: signals that the owner can see (for example "10 writers publish a story in the first month").
   - Non-goals: what the application does not do.
   - The track: `prototype` or `product` (`harness/LIFECYCLE.md`). Recommend one.
   - Constraints: platforms, deadline, budget, laws and regulations, existing systems.
   - Approval required: operations that need the owner every time (money, personal data, publication, legal text, deletion of data).
5. Keep the default AI discretion of the template unless the owner changes it.
6. If the owner wants research (similar products, the market, regulations), research and give the sources. Put the research in `docs/sources/` and only the conclusions in the brief.
7. Find the risks that come from the core value and the constraints. Add each one that you will not solve now to `docs/decisions/deferred-issues.md` as `candidate`.
8. Keep the brief at 200 lines or less. Remove the "proposal" marks that the owner confirmed.
9. Use `verify`, then `demo`. The demonstration asks the owner to approve the brief. After the approval, `demo` sets `status: approved`.

The next phase is `requirements` (track `product`) or `architecture-design` (track `prototype`).
