# Command Interface Contract: Todo Console App

## Overview
This document specifies the command interface contract for the in-memory Python console todo application. It defines the expected input formats, output formats, and behavior for each command.

## Command Syntax

### Add Task
**Command Format**: `add <title> - <description>`
**Description**: Creates a new task with the specified title and description
**Parameters**:
- `<title>`: Task title (non-empty string)
- `<description>`: Task description (string)

**Success Response**: "Added task #<id>: <title> - <description>"
**Error Response**: "Error: Title cannot be empty" (if title is empty)

### View Tasks
**Command Format**: `view`
**Description**: Displays all tasks with their ID, status, title, and description
**Parameters**: None

**Success Response**: 
- List of tasks in format: `<id> [ ]/<X> <title> - <description>`
- "No tasks found" if no tasks exist

### Update Task
**Command Format**: `update <id> - <new_title> - <new_description>`
**Description**: Updates the title and/or description of an existing task
**Parameters**:
- `<id>`: Task ID (positive integer)
- `<new_title>`: New task title (optional, use '-' to skip)
- `<new_description>`: New task description (optional, use '-' to skip)

**Success Response**: "Task #<id> updated successfully"
**Error Response**: "Error: Task with ID <id> not found" (if task doesn't exist)

### Delete Task
**Command Format**: `delete <id>`
**Description**: Removes a task by its ID
**Parameters**:
- `<id>`: Task ID (positive integer)

**Success Response**: "Task #<id> deleted successfully"
**Error Response**: "Error: Task with ID <id> not found" (if task doesn't exist)

### Complete Task
**Command Format**: `complete <id>`
**Description**: Toggles the completion status of a task
**Parameters**:
- `<id>`: Task ID (positive integer)

**Success Response**: "Task #<id> marked as <complete/incomplete>"
**Error Response**: "Error: Task with ID <id> not found" (if task doesn't exist)

### Exit Application
**Command Format**: `exit`
**Description**: Terminates the application
**Parameters**: None

**Success Response**: "Goodbye!" followed by application termination

## Error Handling Contract

### Invalid Command
**Input**: Any command not matching the specified formats
**Response**: "Unknown command: <command>. Available: add, view, update, delete, complete, exit"

### Invalid Task ID
**Input**: Any operation with a non-existent task ID
**Response**: "Error: Task with ID <id> not found"

### Empty Title
**Input**: Add or update command with empty title
**Response**: "Error: Title cannot be empty"

## Expected Behavior

### Input Processing
- Commands are case-insensitive
- Leading/trailing whitespace is trimmed
- Commands are parsed using space delimiters and the '-' separator for add/update

### Output Formatting
- All output is sent to stdout
- Error messages begin with "Error:"
- Success messages provide clear feedback about the action taken

### State Management
- Tasks are stored in-memory only
- Task IDs are assigned sequentially starting from 1
- Deleted task IDs are not reused
- Application state is lost when the application exits

## Valid Command Examples

```
add Buy groceries - Need to get milk, bread, and eggs
view
update 1 - Buy food - Need to get ingredients for dinner
delete 2
complete 1
exit
```

## Invalid Command Examples

```
add - Need to get milk (empty title)
update 999 - New title - New desc (non-existent ID)
complete abc (invalid ID format)
```