# Quickstart Guide: Todo Console App

## Overview
This guide provides instructions for getting started with the in-memory Python console todo application. The app allows you to manage tasks through a command-line interface with five core features.

## Prerequisites
- Python 3.13+ installed on your system
- Basic familiarity with command-line interfaces

## Setup Instructions

1. Clone or download the repository to your local machine
2. Navigate to the project directory
3. Ensure you have Python 3.13+ installed by running:
   ```
   python --version
   ```
4. Run the application:
   ```
   python src/main.py
   ```

## Available Commands

Once the application is running, you can use the following commands:

### Add a Task
```
add <title> - <description>
```
Example:
```
add Buy groceries - Need to get milk, bread, and eggs
```

### View All Tasks
```
view
```
Displays all tasks with their ID, completion status ([ ] or [X]), title, and description.

### Update a Task
```
update <id> - <new_title> - <new_description>
```
Example:
```
update 1 - Buy food - Need to get ingredients for dinner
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

## Sample Session

Here's an example of how to use the application:

```
Welcome to the Todo App!
Commands: add <title> - <desc>, view, update <id> - <title> - <desc>,
          delete <id>, complete <id>, exit

Enter command: add Buy groceries - Need to get milk, bread, and eggs

Added task #1: Buy groceries - Need to get milk, bread, and eggs

Enter command: add Finish report - Complete the quarterly report for work

Added task #2: Finish report - Complete the quarterly report for work

Enter command: view

1 [ ] Buy groceries - Need to get milk, bread, and eggs
2 [ ] Finish report - Complete the quarterly report for work

Enter command: complete 1

Task #1 marked as complete

Enter command: view

1 [X] Buy groceries - Need to get milk, bread, and eggs
2 [ ] Finish report - Complete the quarterly report for work

Enter command: exit

Goodbye!
```

## Error Handling

The application handles invalid inputs gracefully:

- Unknown commands will display an error message
- Operations on non-existent task IDs will display an appropriate message
- Malformed commands will prompt with usage instructions

## Troubleshooting

### Common Issues
- **Command not recognized**: Ensure you're using the correct command format
- **Task ID not found**: Verify the task ID exists by using the `view` command
- **Application crashes**: Check that you're using Python 3.13+

### Getting Help
If you encounter issues, verify your Python version and ensure all files are in the correct directory structure as specified in the plan.