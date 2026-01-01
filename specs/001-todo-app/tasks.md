# Tasks: Phase I Todo CLI Application

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan with src/, tests/ directories
- [x] T002 Initialize Python 3.12 project with pyproject.toml and UV dependencies management
- [x] T003 [P] Configure linting and formatting tools (black, flake8, mypy)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create src/models/ directory structure
- [x] T005 Create src/services/ directory structure
- [x] T006 Create src/repositories/ directory structure
- [x] T007 Create src/utils/ directory structure
- [x] T008 Create src/cli/ directory structure
- [x] T009 Create tests/unit/ directory structure
- [x] T010 Create tests/integration/ directory structure
- [x] T011 Create pyproject.toml with setuptools.build_meta backend

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks to their todo list with a title and optional description

**Independent Test**: Can be fully tested by adding tasks with titles and descriptions and verifying they appear in the task list, delivering the core value of a todo application.

### Implementation for User Story 1

- [x] T012 [P] [US1] Create Task model in src/models/task.py with id, title, description, completed, created_at, updated_at attributes using dataclass
- [x] T013 [P] [US1] Create InMemoryTaskRepository interface and implementation in src/repositories/in_memory_task_repository.py
- [x] T014 [US1] Implement add_task method in TaskService in src/services/task_service.py
- [x] T015 [US1] Implement add task functionality in TodoCLI in src/cli/todo_cli.py with menu option
- [x] T016 [US1] Add type hints to all functions and methods for US1

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Users can view all their tasks with their completion status

**Independent Test**: Can be fully tested by adding tasks and viewing them in a list format, delivering visibility into the user's tasks.

### Implementation for User Story 2

- [x] T017 [P] [US2] Add get_all_tasks method to TaskService in src/services/task_service.py
- [x] T018 [US2] Implement view tasks functionality in TodoCLI in src/cli/todo_cli.py with menu option
- [x] T019 [US2] Add type hints to all functions and methods for US2

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P2)

**Goal**: Users can update the title or description of an existing task

**Independent Test**: Can be fully tested by updating existing tasks and verifying the changes are saved, delivering the ability to modify task information.

### Implementation for User Story 3

- [x] T020 [P] [US3] Add update_task method to TaskService in src/services/task_service.py
- [x] T021 [US3] Implement update task functionality in TodoCLI in src/cli/todo_cli.py with menu option
- [x] T022 [US3] Add type hints to all functions and methods for US3

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Mark Tasks as Complete (Priority: P2)

**Goal**: Users can mark tasks as complete/incomplete by ID with toggle functionality

**Independent Test**: Can be fully tested by marking tasks as complete and viewing the updated status, delivering the ability to track task completion.

### Implementation for User Story 4

- [x] T023 [P] [US4] Add mark_complete_task method to TaskService in src/services/task_service.py
- [x] T024 [US4] Implement mark complete functionality in TodoCLI in src/cli/todo_cli.py with menu option
- [x] T025 [US4] Add type hints to all functions and methods for US4

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Users can remove tasks from their list

**Independent Test**: Can be fully tested by deleting tasks and verifying they no longer appear in the list, delivering the ability to remove unwanted tasks.

### Implementation for User Story 5

- [x] T026 [P] [US5] Add delete_task method to TaskService in src/services/task_service.py
- [x] T027 [US5] Implement delete task functionality in TodoCLI in src/cli/todo_cli.py with menu option
- [x] T028 [US5] Add type hints to all functions and methods for US5

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T029 [P] Documentation updates in README.md
- [x] T030 Complete main menu with all options in TodoCLI in src/cli/todo_cli.py
- [x] T031 [P] Create validation utilities in src/utils/validation.py for checking title lengths, empty strings, and valid UUIDs
- [x] T032 Add error handling for invalid inputs and operations in CLI
- [x] T033 Add logging for all operations in the application
- [x] T034 Add validation for all user inputs using the validation utilities
- [x] T035 Run complete application test to ensure all features work together
- [x] T036 Add __init__.py files to make all directories proper Python packages
- [x] T037 Update pyproject.toml with proper entry points for the CLI application

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Models before services
- Services before CLI functionality
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Create Task model in src/models/task.py with id, title, description, completed, created_at, updated_at attributes using dataclass"
Task: "Create InMemoryTaskRepository interface and implementation in src/repositories/in_memory_task_repository.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence