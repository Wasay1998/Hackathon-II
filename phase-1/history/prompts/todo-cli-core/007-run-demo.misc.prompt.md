---
id: 7
title: Run Phase-1 Todo CLI Demo
stage: misc
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: todo-cli-core
branch: 001-todo-cli-core
user: VSTAR COM
command: none
labels: ["demo", "execution", "python"]
links:
  spec: specs/001-todo-cli-core/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - demo.py
tests:
  - none
---

## Prompt

ok now run the project

## Response snapshot

I have created and executed a `demo.py` script to demonstrate the full workflow, since the state is in-memory and resets between regular CLI calls.

### Workflow:
- Initialized empty list.
- Added 3 tasks.
- Listed tasks.
- Completed task ID 1.
- Deleted task ID 3.
- Final list verification.

## Outcome

- ✅ Impact: Successfully demonstrated all core features of the Todo CLI.
- 🧪 Tests: n/a
- 📁 Files: Created `demo.py`.
- 🔁 Next prompts: Continue to Phase-2 or finish.
- 🧠 Reflection: The demo script is necessary because individual `python src/todo.py` calls create new process instances, wiping the in-memory `TodoService` state.

## Evaluation notes (flywheel)

- Failure modes observed: Identifed that separate CLI calls don't persist state (expected per constitution).
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): n/a
