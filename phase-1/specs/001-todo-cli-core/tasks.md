# Tasks: Todo CLI Core

**Input**: Design documents from `specs/001-todo-cli-core/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel
- **[Story]**: [US1], [US2], [US3], [US4]
- Exact file paths included in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 [P] Create directory structure `src/core/`, `tests/unit/`, `tests/integration/` per plan
- [x] T002 [P] Initialize empty `src/core/__init__.py`
- [x] T003 [P] Configure `pytest` and linting in `pyproject.toml` (if needed) or root

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data models and plumbing

- [x] T004 Create `TodoTask` dataclass in `src/core/models.py`
- [x] T005 Initialize `TodoService` class with in-memory list in `src/core/service.py`

**Checkpoint**: Foundation ready - user story implementation can now begin

## Phase 3: User Story 1 - Add a Todo (Priority: P1) 🎯 MVP

**Goal**: Allow users to add a new task via CLI.

**Independent Test**: Running `python src/todo.py add "Task"` returns confirmation.

- [x] T006 [P] [US1] Create unit test for `add` method in `tests/unit/test_service.py`
- [x] T007 [US1] Implement `add` method in `src/core/service.py`
- [x] T008 [US1] Implement `add` CLI argument parsing in `src/todo.py`

**Checkpoint**: US1 fully functional

## Phase 4: User Story 2 - List Todos (Priority: P1)

**Goal**: Display all tasks in a clear list.

**Independent Test**: Running `python src/todo.py list` shows added tasks.

- [x] T009 [P] [US2] Create unit test for `get_all` method in `tests/unit/test_service.py`
- [x] T010 [US2] Implement `get_all` method in `src/core/service.py`
- [x] T011 [US2] Implement `list` CLI command in `src/todo.py`

**Checkpoint**: US1 and US2 functional together

## Phase 5: User Story 3 - Complete a Todo (Priority: P2)

**Goal**: Mark a task as completed.

**Independent Test**: Running `python src/todo.py complete 1` changes status.

- [x] T012 [P] [US3] Create unit test for `complete` method in `tests/unit/test_service.py`
- [x] T013 [US3] Implement `complete` method in `src/core/service.py`
- [x] T014 [US3] Implement `complete` CLI command in `src/todo.py`

## Phase 6: User Story 4 - Remove a Todo (Priority: P3)

**Goal**: Delete a task from the list.

**Independent Test**: Running `python src/todo.py delete 1` removes the task.

- [x] T015 [P] [US4] Create unit test for `delete` method in `tests/unit/test_service.py`
- [x] T016 [US4] Implement `delete` method in `src/core/service.py`
- [x] T017 [US4] Implement `delete` CLI command in `src/todo.py`

## Phase 7: Polish & Integration

**Purpose**: Error handling and final validation.

- [x] T018 [P] Implement integration tests for full CLI flow in `tests/integration/test_cli.py`
- [x] T019 Add help text and error handling for invalid IDs in `src/todo.py`
- [x] T020 Run `quickstart.md` validation to ensure judge-readiness

## Dependencies & Execution Order

1. **Setup & Foundation** (T001-T005) must complete first.
2. **User Story 1** (Add) is the MVP and must be completed to test any other story.
3. **User Story 2** (List) follows to verify Story 1.
4. **Stories 3 & 4** (Complete/Delete) can proceed in parallel once 1 & 2 are stable.

## Implementation Strategy

1. **Phase 1-3**: Complete Setup, Foundation, and US1 → **MVP Achievement**.
2. **Incremental**: Add List (US2), then Complete (US3), finally Delete (US4).
3. **Refine**: Apply error handling and integration checks in Phase 7.
