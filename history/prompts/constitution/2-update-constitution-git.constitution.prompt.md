---
id: 2
title: Update Constitution Git Workflow
stage: constitution
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: claude
command: sp.constitution
labels: [constitution,git,workflow,spec]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```text
Update the Constitution to include a Git Workflow Rule: For every new specification (/sp.specify), a dedicated Git branch must be created with the specification name. All planning and implementation for that spec must happen on its branch, and it should only be merged into the main branch after successful completion.
```

## Response snapshot

Updated the constitution to include a new Git Workflow Rule as Principle VII: "Git Workflow Rule - Branch Per Specification". The new principle requires that for every new specification, a dedicated Git branch must be created with the specification name, and all work for that spec must happen on its branch until successful completion. This ensures proper isolation of features and maintains main branch stability. The constitution version was incremented from 1.0.0 to 1.1.0 to reflect this new principle addition.

## Outcome

- ✅ Impact: Added Git Workflow Rule to constitution, version updated to 1.1.0
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with new principle
- 🔁 Next prompts: Continue with project development following new workflow rule
- 🧠 Reflection: Constitution now includes proper git workflow governance for feature isolation

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Apply new git workflow rule to future features