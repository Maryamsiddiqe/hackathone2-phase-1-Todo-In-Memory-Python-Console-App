# Todo Console App

A simple command-line todo application with in-memory storage, built with Python.

## Features

- Add tasks with titles and descriptions
- View all tasks with completion status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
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
add <title> [description]
```
Example:
```
add Buy groceries Need to get milk, bread, and eggs
```

### View All Tasks
```
list
```
Displays all tasks with their ID, completion status ([ ] or [X]), title, and description.

### Update a Task
```
update <id> [title] [description]
```
Example:
```
update 1 Buy food Need to get ingredients for dinner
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
Toggles the completion status of the task.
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
> add Buy groceries Need to get milk, bread, and eggs

Added task #1: Buy groceries - Need to get milk, bread, and eggs
> list

1 [ ] Buy groceries - Need to get milk, bread, and eggs
> complete 1

Task #1 marked as complete
> list

1 [X] Buy groceries - Need to get milk, bread, and eggs
> help

add <title> [description]          - Add a new task
delete <id>                        - Delete a task by ID
update <id> [title] [desc]         - Update a task's title and/or description
list                               - List all tasks
complete <id>                      - Mark a task as complete/incomplete
help                               - Show this help message
exit                               - Exit the application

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