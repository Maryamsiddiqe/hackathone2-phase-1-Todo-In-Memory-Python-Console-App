# Implementation Plan: Todo Console App

**Branch**: `001-todo-console-app` | **Date**: 2026-01-06 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-todo-console-app/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan outlines the implementation of a command-line todo application with in-memory storage. The application will support five core features: adding, viewing, updating, deleting, and marking tasks as complete/incomplete. The implementation will follow clean code principles with a modular architecture separating concerns between the CLI interface, task management logic, and data models. The application will run in a continuous loop accepting simple commands and handling invalid inputs gracefully.

## Technical Context

**Language/Version**: Python 3.13+ (as specified in constitution and feature requirements)
**Primary Dependencies**: Python standard library only (as specified in constitution and feature requirements)
**Storage**: In-memory storage using Python data structures (list of Task objects) as required by feature specification
**Testing**: Manual console tests based on acceptance criteria from spec (no automated unit tests required for MVP)
**Target Platform**: Cross-platform console application (Windows, macOS, Linux) - runs wherever Python 3.13+ is available
**Project Type**: Single project (console application) - determines source structure
**Performance Goals**: Minimal - application should respond to commands instantly (no specific performance targets beyond responsiveness)
**Constraints**:
- No external dependencies beyond Python standard library
- In-memory storage only (no file persistence)
- Console-based interface only (no GUI)
- Clean, modular, readable code with type hints and separation of concerns
**Scale/Scope**: Single-user application with limited scale (designed for personal use, not concurrent users)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Constitution Alignment Verification (Pre-Design):**
- ✅ Python-First Implementation: Using Python 3.13+ with only standard library
- ✅ Clean Code Architecture: Modular structure with type hints, error handling, separation of concerns
- ✅ Core Task Management Features: All 5 essential features (Add, Delete, Update, View, Mark Complete) included
- ✅ In-Memory Storage: Using in-memory storage only as required
- ✅ Console-Based CLI Interface: Providing console-based CLI with input loop
- ✅ Spec-Driven Development: Following spec-driven approach as evidenced by this plan

**Constitution Alignment Verification (Post-Design):**
- ✅ Python-First Implementation: Implementation uses only Python 3.13+ standard library
- ✅ Clean Code Architecture: Code structure separates concerns (models, task management, CLI) with type hints
- ✅ Core Task Management Features: All 5 features addressed in TaskManager class design
- ✅ In-Memory Storage: TaskList class manages tasks in memory without persistence
- ✅ Console-Based CLI Interface: main.py provides command loop and input handling
- ✅ Spec-Driven Development: Design directly implements requirements from feature specification

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-console-app/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── main.py              # CLI loop and command parser
├── task_manager.py      # Handles all task operations (add, delete, update, etc.)
└── models.py            # Task dataclass definition

README.md                # Setup instructions and command examples
```

**Structure Decision**: Single project structure selected as appropriate for a console application. The architecture separates concerns with models.py containing the Task dataclass, task_manager.py handling all business logic for task operations, and main.py containing the CLI loop and command parsing logic.

## Architecture Sketch

```
┌─────────────────┐    parses     ┌──────────────────┐
│   CLI Loop      │ ────────────→ │ Command Router   │
│   (main.py)     │               │   (main.py)      │
└─────────────────┘               └──────────────────┘
                                               │
                                               │ calls
                                               ▼
                              ┌──────────────────────────┐
                              │   Task Manager           │
                              │   (task_manager.py)      │
                              └──────────────────────────┘
                                               │
                                               │ operates on
                                               ▼
                               ┌─────────────────────────┐
                               │      Task Objects       │
                               │      (models.py)        │
                               └─────────────────────────┘
```

## Key Decisions

| Decision | Option Selected | Rationale |
|----------|----------------|-----------|
| Task Storage | List of Task objects | More structured than dictionaries, allows for type hints and cleaner code |
| Command Parsing | String splitting with validation | Simple and sufficient for the required commands, no need for complex parsing |
| ID Assignment | Auto-increment from counter | Sequential IDs are easier to manage and predict for users |
| Error Handling | Graceful error messages | Aligns with requirement to handle invalid inputs gracefully |
| Status Representation | Boolean field in Task | Simple and efficient way to track completion status |

## Code Outlines

### models.py
```python
from dataclasses import dataclass
from typing import List

@dataclass
class Task:
    """Represents a single todo item."""
    id: int
    title: str
    description: str
    completed: bool = False

class TaskList:
    """Manages a collection of tasks."""
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str) -> Task:
        # Creates and adds a new task with auto-assigned ID

    def get_task(self, task_id: int) -> Task:
        # Retrieves a task by ID

    def get_all_tasks(self) -> List[Task]:
        # Returns all tasks

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        # Updates task details by ID

    def delete_task(self, task_id: int) -> bool:
        # Deletes a task by ID

    def toggle_task_status(self, task_id: int) -> bool:
        # Toggles completion status of a task
```

### task_manager.py
```python
from models import TaskList, Task
from typing import List, Optional

class TaskManager:
    """Handles all task operations and business logic."""
    def __init__(self):
        self.task_list = TaskList()

    def add_task(self, title: str, description: str) -> str:
        # Adds a new task and returns success message

    def view_tasks(self) -> str:
        # Returns formatted string of all tasks

    def update_task(self, task_id: int, title: str = None, description: str = None) -> str:
        # Updates task and returns appropriate message

    def delete_task(self, task_id: int) -> str:
        # Deletes task and returns appropriate message

    def complete_task(self, task_id: int) -> str:
        # Toggles task completion status and returns appropriate message
```

### main.py
```python
import sys
from task_manager import TaskManager

def main():
    """Main entry point for the todo application."""
    task_manager = TaskManager()

    print("Welcome to the Todo App!")
    print("Commands: add <title> - <desc>, view, update <id> - <title> - <desc>,")
    print("          delete <id>, complete <id>, exit")

    while True:
        try:
            command = input("\nEnter command: ").strip()
            if not command:
                continue

            result = process_command(command, task_manager)
            print(result)

            if command.lower().startswith('exit'):
                break

        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

def process_command(command: str, task_manager: TaskManager) -> str:
    """Processes user commands and routes to appropriate handlers."""
    parts = command.split()
    if not parts:
        return "Invalid command. Type 'help' for available commands."

    cmd = parts[0].lower()

    if cmd == 'add':
        return handle_add(parts, task_manager)
    elif cmd == 'view':
        return task_manager.view_tasks()
    elif cmd.startswith('update'):
        return handle_update(parts, task_manager)
    elif cmd.startswith('delete'):
        return handle_delete(parts, task_manager)
    elif cmd.startswith('complete'):
        return handle_complete(parts, task_manager)
    elif cmd == 'exit':
        return "Goodbye!"
    else:
        return f"Unknown command: {cmd}. Available: add, view, update, delete, complete, exit"

def handle_add(parts: list, task_manager: TaskManager) -> str:
    # Parses add command and calls task manager

def handle_update(parts: list, task_manager: TaskManager) -> str:
    # Parses update command and calls task manager

def handle_delete(parts: list, task_manager: TaskManager) -> str:
    # Parses delete command and calls task manager

def handle_complete(parts: list, task_manager: TaskManager) -> str:
    # Parses complete command and calls task manager

if __name__ == "__main__":
    main()
```

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
