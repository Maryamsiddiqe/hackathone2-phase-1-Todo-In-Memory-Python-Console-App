# Data Model: Todo Console App

## Overview
This document defines the data structures and relationships for the in-memory Python console todo application.

## Core Entities

### Task
Represents a single todo item in the system.

**Attributes**:
- `id` (int): Unique identifier for the task, auto-assigned incrementally
- `title` (str): Title or brief description of the task
- `description` (str): Detailed description of the task
- `completed` (bool): Status indicator, True if task is completed, False otherwise

**Example**:
```python
Task(
    id=1,
    title="Buy groceries",
    description="Need to get milk, bread, and eggs",
    completed=False
)
```

## Data Relationships

### TaskList
Manages a collection of Task objects and provides operations for the task management system.

**Attributes**:
- `_tasks` (List[Task]): Internal list storing all Task objects
- `_next_id` (int): Counter for assigning the next unique ID to new tasks

**Operations**:
- `add_task(title: str, description: str) -> Task`: Creates and adds a new task with auto-assigned ID
- `get_task(task_id: int) -> Task`: Retrieves a task by its ID
- `get_all_tasks() -> List[Task]`: Returns all tasks in the list
- `update_task(task_id: int, title: str = None, description: str = None) -> bool`: Updates task details by ID
- `delete_task(task_id: int) -> bool`: Removes a task by ID
- `toggle_task_status(task_id: int) -> bool`: Toggles the completion status of a task

## Data Validation Rules

### Task Creation
- Title must not be empty
- ID must be unique within the TaskList
- Completed status defaults to False

### Task Updates
- Task must exist before updating
- Title and description can be updated independently
- ID cannot be changed after creation

### Task Deletion
- Task must exist before deletion
- Deletion is permanent

## State Transitions

### Task Completion Status
- Initial state: `completed = False`
- Transition to complete: `completed = True` (via toggle operation)
- Transition to incomplete: `completed = False` (via toggle operation)

## Data Constraints

### Uniqueness
- Each Task must have a unique ID within the TaskList
- IDs are assigned sequentially starting from 1

### Integrity
- Task objects must have valid data types for all attributes
- No null values allowed for id, title, or description
- Completed status must be a boolean value

## In-Memory Storage Design

### Storage Mechanism
- Tasks are stored in a Python list within the TaskList class
- No persistence to files or databases in this implementation
- Data is lost when the application terminates

### Performance Characteristics
- O(1) for adding tasks to the end of the list
- O(n) for searching tasks by ID
- O(n) for deleting tasks (due to search and list reorganization)
- Memory usage scales linearly with the number of tasks