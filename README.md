# Todo Console App

A comprehensive command-line todo application with in-memory storage, built with Python.

## Features

- Add tasks with titles, descriptions, and priorities
- Assign tags to tasks for better organization
- Set due dates for tasks
- Create recurring tasks (daily, weekly, monthly, yearly)
- View all tasks with completion status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete (with recurring task support)
- Search tasks by content
- Filter tasks by priority, tags, completion status, or due dates
- Sort tasks by priority, title, completion status, or creation date
- Clean, intuitive command-line interface

## Prerequisites

- Python 3.13 or higher

## Setup

1. Clone or download this repository
2. Navigate to the project directory
3. Run the application:

```bash
python src/main.py
```

## Usage

Once the application is running, you can use the following commands:

### Help
```
help
```
Displays the help menu with all available commands.

### Add a Task
```
add <title> [description] [priority]
```
Priority is optional and defaults to 'medium'. Valid values are 'low', 'medium', 'high'.
Example:
```
add Buy groceries Need to get milk, bread, and eggs high
```

### Tag a Task
```
tag <id> <tag1> [tag2] [tag3]...
```
Add tags to a task for better organization.
Example:
```
tag 1 shopping urgent
```

### Set Due Date
```
due <id> <YYYY-MM-DD>
```
Set a due date for a task.
Example:
```
due 1 2026-01-15
```

### Set Recurrence
```
recur <id> <pattern>
```
Make a task recurring with the specified pattern. Valid patterns: daily, weekly, monthly, yearly.
Example:
```
recur 1 weekly
```

### View All Tasks
```
list
```
Displays all tasks with their ID, completion status ([ ] or [X]), title, priority, tags, and description.

### View Tasks with Filtering
```
list [all|complete|incomplete]
```
Display tasks with optional filtering.
Examples:
```
list all
list complete
list incomplete
```

### Search Tasks
```
search <query>
```
Search for tasks containing the query text in title, description, or tags.
Example:
```
search groceries
```

### Filter Tasks
```
filter <category> <value>
```
Filter tasks by category and value.
Categories and values:
- priority: low, medium, high, all
- tag: any tag name
- completed: true, false, all
- due: all, none, (other values currently show tasks with due dates)
Example:
```
filter priority high
filter tag shopping
filter completed false
```

### Sort Tasks
```
sort <criteria>
```
Sort tasks by specified criteria. Valid criteria: priority, title, completed, created_at.
Example:
```
sort priority
sort title
```

### Update a Task
```
update <id> [title] [description] [priority]
```
Example:
```
update 1 Buy food Need to get ingredients for dinner high
```

### Delete a Task
```
delete <id>
```
Example:
```
delete 1
```

### Mark Task Complete/Incomplete
```
complete <id>
```
Toggles the completion status of the task. If the task is recurring, creates a new instance.
Example:
```
complete 1
```

### Exit the Application
```
exit
```
Terminates the application and returns control to the command line.

## Example Session

```
Welcome to the Todo Python Console App! Type 'help' for available commands or 'exit' to quit.
> add Buy groceries Need to get milk, bread, and eggs high

Added task #1: Buy groceries - Need to get milk, bread, and eggs
> tag 1 shopping urgent

Tags added to task #1 successfully
> due 1 2026-01-15

Due date set for task #1 successfully
> list

1 [ ] Buy groceries (high) [shopping, urgent] - Need to get milk, bread, and eggs
> complete 1

Task #1 marked as complete. New recurring instance created as task #2.
> list

1 [X] Buy groceries (high) [shopping, urgent] - Need to get milk, bread, and eggs
2 [ ] Buy groceries (high) [shopping, urgent] - Need to get milk, bread, and eggs
> filter priority high

1 [X] Buy groceries (high) [shopping, urgent] - Need to get milk, bread, and eggs
2 [ ] Buy groceries (high) [shopping, urgent] - Need to get milk, bread, and eggs
> help

add <title> [description] [priority]  - Add a new task
tag <id> <tag1> [tag2]...            - Add tags to a task
due <id> <YYYY-MM-DD>                - Set due date for a task
recur <id> <pattern>                 - Set recurrence pattern for a task
search <query>                       - Search tasks by content
filter <category> <value>            - Filter tasks by criteria
sort <criteria>                      - Sort tasks by criteria
list [all|complete|incomplete]       - List tasks with optional filter
update <id> [title] [desc] [priority] - Update a task's details
delete <id>                          - Delete a task by ID
complete <id>                        - Mark a task as complete/incomplete
help                                 - Show this help message
exit                                 - Exit the application

> exit

Goodbye!
```

## Architecture

The application follows a clean, modular architecture:

- `src/main.py`: Contains the CLI loop and command parsing logic
- `src/task_manager.py`: Handles all task operations and business logic
- `src/models.py`: Defines the Task dataclass and TaskList manager

## Design Principles

This application follows the principles outlined in the project constitution:

- Python-first implementation using only standard library
- Clean code architecture with separation of concerns
- In-memory storage for simplicity
- Console-based interface for accessibility
- Spec-driven development approach

## Running the Application

To run the application, execute the following command from the project root:

```bash
python -m src.main
```

Or if src is in your Python path:

```bash
python src/main.py
```