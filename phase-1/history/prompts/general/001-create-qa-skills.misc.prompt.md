---
id: 1
title: Create QA Agent Skills for Todo App
stage: misc
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: VSTAR COM
command: none
labels: ["qa", "skills", "setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .claude/skills/bug-reproduction-script.md
  - .claude/skills/acceptance-test-validator.md
  - .claude/skills/regression-suite-runner.md
tests:
  - none
---

## Prompt

create 3 skills for the QA Agent in .claude/skills
project: Todo App (Phase-1)

## Response snapshot

I have created 3 specialized skills for the QA Agent in `.claude/skills/`.

1. **bug-reproduction-script**: Automates the creation of deterministic bug reproduction scripts.
2. **acceptance-test-validator**: Validates feature implementation against specified Acceptance Criteria.
3. **regression-suite-runner**: Handles full test suite execution and protects against regressions.

## Outcome

- ✅ Impact: Established core QA automation capabilities for the project.
- 🧪 Tests: No tests run; artifact creation only.
- 📁 Files: Created 3 skill definition files and initialized directory structure.
- 🔁 Next prompts: Use these skills during the implementation and testing phases.
- 🧠 Reflection: Skills were designed to be modular and deterministic, following the requested QA agent ownership.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): Add a skill for performance profiling.
