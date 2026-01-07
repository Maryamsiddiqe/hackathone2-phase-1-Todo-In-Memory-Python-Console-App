---

description: "Task list for todo console app implementation"
---

# Tasks: Todo Console App

**Input**: Design documents from `/specs/001-todo-console-app/`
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

- [X] T001 Create project structure with src directory per implementation plan
- [X] T002 [P] Create src/models.py file for Task dataclass
- [X] T003 [P] Create src/task_manager.py file for task operations
- [X] T004 [P] Create src/main.py file for CLI loop

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 [P] Implement Task dataclass in src/models.py with id, title, description, completed attributes
- [X] T006 [P] Implement TaskList class in src/models.py with in-memory storage and operations
- [X] T007 Implement TaskManager class in src/task_manager.py with add_task method
- [X] T008 Implement TaskManager.view_tasks method in src/task_manager.py
- [X] T009 Implement TaskManager.update_task method in src/task_manager.py
- [X] T010 Implement TaskManager.delete_task method in src/task_manager.py
- [X] T011 Implement TaskManager.complete_task method in src/task_manager.py
- [X] T012 Create main CLI loop structure in src/main.py
- [X] T013 Implement command parsing in src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and description, automatically assigning unique IDs

**Independent Test**: Can be fully tested by adding a task with title and description and verifying it appears in the task list with a unique ID.

### Implementation for User Story 1

- [X] T014 [US1] Implement TaskList.add_task method to create and add tasks with auto-assigned ID
- [X] T015 [US1] Implement TaskManager.add_task method to handle add operations
- [X] T016 [US1] Implement handle_add function in src/main.py to parse add command
- [X] T017 [US1] Connect add command in process_command function to handle_add
- [X] T018 [US1] Add validation to ensure title is not empty when adding tasks
- [X] T019 [US1] Test adding tasks with proper formatting and unique ID assignment

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Allow users to view all tasks in a clear format showing ID, status, title, and description

**Independent Test**: Can be fully tested by adding tasks and then viewing the task list to confirm all tasks are displayed with proper formatting.

### Implementation for User Story 2

- [X] T020 [US2] Implement TaskList.get_all_tasks method to return all tasks
- [X] T021 [US2] Implement TaskManager.view_tasks method to format task display
- [X] T022 [US2] Implement proper formatting for tasks: ID [ ]/[X] Title - Description
- [X] T023 [US2] Handle case when no tasks exist with "No tasks found" message
- [X] T024 [US2] Connect view command in process_command function to TaskManager.view_tasks
- [X] T025 [US2] Test viewing tasks with proper formatting and empty list handling

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Allow users to toggle the completion status of tasks by ID

**Independent Test**: Can be fully tested by adding a task, marking it complete, verifying the status changed, then marking it incomplete again.

### Implementation for User Story 3

- [X] T026 [US3] Implement TaskList.toggle_task_status method to toggle completion status
- [X] T027 [US3] Implement TaskManager.complete_task method to handle completion operations
- [X] T028 [US3] Implement handle_complete function in src/main.py to parse complete command
- [X] T029 [US3] Connect complete command in process_command function to handle_complete
- [X] T030 [US3] Test toggling task completion status works correctly

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

**Goal**: Allow users to update the title or description of existing tasks by ID

**Independent Test**: Can be fully tested by adding a task, updating its title or description, and verifying the changes are reflected.

### Implementation for User Story 4

- [X] T031 [US4] Implement TaskList.get_task method to retrieve task by ID
- [X] T032 [US4] Enhance TaskList.update_task method to update title/description by ID
- [X] T033 [US4] Implement TaskManager.update_task method to handle update operations
- [X] T034 [US4] Implement handle_update function in src/main.py to parse update command
- [X] T035 [US4] Connect update command in process_command function to handle_update
- [X] T036 [US4] Add validation to ensure task exists before updating
- [X] T037 [US4] Test updating task details works correctly

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P2)

**Goal**: Allow users to delete tasks by ID

**Independent Test**: Can be fully tested by adding tasks, deleting one, and verifying it no longer appears in the task list.

### Implementation for User Story 5

- [X] T038 [US5] Implement TaskList.delete_task method to remove task by ID
- [X] T039 [US5] Implement TaskManager.delete_task method to handle deletion operations
- [X] T040 [US5] Implement handle_delete function in src/main.py to parse delete command
- [X] T041 [US5] Connect delete command in process_command function to handle_delete
- [X] T042 [US5] Add validation to ensure task exists before deletion
- [X] T043 [US5] Test deleting tasks works correctly

**Checkpoint**: At this point, User Stories 1, 2, 3, 4 AND 5 should all work independently

---

## Phase 8: User Story 6 - Exit the Application (Priority: P3)

**Goal**: Provide a clean way for users to exit the application

**Independent Test**: Can be fully tested by entering the exit command and verifying the application terminates.

### Implementation for User Story 6

- [X] T044 [US6] Implement exit command handling in process_command function
- [X] T045 [US6] Ensure application terminates cleanly when exit command is entered
- [X] T046 [US6] Test exit functionality works correctly

**Checkpoint**: At this point, all user stories should be independently functional

---

## Phase 9: Error Handling & Edge Cases (Priority: P2)

**Goal**: Handle invalid commands, invalid task IDs, and other edge cases gracefully

### Implementation for Error Handling

- [X] T047 [P] Implement validation for invalid command inputs with appropriate error messages
- [X] T048 [P] Implement validation for non-existent task IDs with appropriate error messages
- [X] T049 [P] Handle empty titles during add/update operations with error messages
- [X] T050 [P] Handle commands with missing arguments gracefully
- [X] T051 [P] Handle commands with extra spaces or special characters
- [X] T052 [P] Ensure application doesn't crash on invalid inputs

**Checkpoint**: Error handling implemented for all edge cases

---

## Phase 10: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T053 [P] Add proper error handling and exception management throughout the application
- [X] T054 [P] Add type hints to all functions and methods for better code clarity
- [X] T055 [P] Improve code documentation with docstrings
- [X] T056 [P] Ensure consistent formatting and adherence to clean code principles
- [X] T057 [P] Test complete application flow with all commands
- [X] T058 [P] Update README.md with setup instructions and example usage of all commands
- [X] T059 [P] Verify all acceptance criteria from spec are met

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 6 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Stories 1 and 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Tasks)
4. Complete Phase 4: User Story 2 (View Tasks)
5. **STOP and VALIDATE**: Test User Stories 1 and 2 independently
6. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 & 2 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 3 → Test independently → Deploy/Demo
4. Add User Story 4 → Test independently → Deploy/Demo
5. Add User Story 5 → Test independently → Deploy/Demo
6. Add User Story 6 → Test independently → Deploy/Demo
7. Add Error Handling → Test all edge cases → Deploy/Demo
8. Add Polish → Final validation → Complete implementation
9. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Add Tasks)
   - Developer B: User Story 2 (View Tasks)
   - Developer C: User Story 3 (Complete Tasks)
   - Developer D: User Story 4 (Update Tasks)
   - Developer E: User Story 5 (Delete Tasks)
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence