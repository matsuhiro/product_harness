# Value-core cases

Decisions of the owner about the core value in [../product/brief.md](../product/brief.md). The format and the use: [../../harness/REGISTERS.md](../../harness/REGISTERS.md) ("Value-core cases"). Read this file before you ask the owner a question about the core value.

## Cases

### VC-1: Which form does the generic harness have?
- Status: adopted
- Question: Is the generic harness a template with a generator, a workspace for many applications, or a Claude Code plugin?
- Decision: A template repository with a generator (`scripts/new-app`). Generic learnings of applications come back to the template. The template also uses the harness for its own work.
- Reason: Each application gets its own repository and records. The template stays the one source of the core files.
- Core value item: Each application starts with the best current harness. Learnings flow back.
- Applies to: The structure of the template, the manifest, the sync and upstream flows.
- Does not apply to: The tools inside an application.
- Decided by: human:matsuhiro, 2026-12-08
- Source: The answer to the first question of the build session (recommended option).
- Revisit when: The owner wants to distribute the harness to other people or teams.

### VC-2: Does the harness depend on an outside lifecycle framework?
- Status: adopted
- Question: Is the lifecycle of an application its own light lifecycle, an integration with AI-DLC, or only the work cycle?
- Decision: Its own light lifecycle (Discover, Specify, Design, Build, Release, Improve) with tracks, built on the work cycle. No dependency on AI-DLC.
- Reason: Two systems with their own records need rules about the ownership of each file and many exceptions.
- Core value item: One owner for each rule. Process in proportion to the risk.
- Applies to: `harness/LIFECYCLE.md`, the phase skills.
- Does not apply to: An application that the owner decides to run with a different framework.
- Decided by: human:matsuhiro, 2026-12-08
- Source: The answer to the second question of the build session (recommended option).
- Revisit when: An application needs a regulated process (audit log, approvals for each deliverable).

### VC-3: In which language are the harness files written?
- Status: adopted
- Question: In which language are the rules, the skills, the knowledge, and the templates written?
- Decision: English in the style of Simplified Technical English (STE). Messages to the owner are in the owner's language (Japanese for this owner).
- Reason: Agents follow short, controlled English well.
- Core value item: The agent follows the harness without misunderstanding.
- Applies to: All files of the harness and the knowledge.
- Does not apply to: Text that an application shows to its users. Quotations of the owner.
- Decided by: human:matsuhiro, 2026-12-08
- Source: The answer to the third question of the build session (recommended option).
- Revisit when: A person who does not read English becomes an owner of an application.
