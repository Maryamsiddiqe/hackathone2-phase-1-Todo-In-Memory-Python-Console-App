"""
Main module for the Todo Console App.

This module contains the CLI loop and command parsing logic.
"""
import sys
from task_manager import TaskManager


def main():
    """Main entry point for the todo application."""
    task_manager = TaskManager()

    print("Welcome to the Todo Python Console App! Type 'help' for available commands or 'exit' to quit.")

    while True:
        try:
            command = input("> ").strip()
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

    print("Goodbye!")


def process_command(command: str, task_manager: TaskManager) -> str:
    """Processes user commands and routes to appropriate handlers."""
    parts = command.split()
    if not parts:
        return "Invalid command. Type 'help' for available commands."

    cmd = parts[0].lower()

    if cmd == 'add':
        return handle_add(parts, task_manager)
    elif cmd == 'list':
        return task_manager.view_tasks()
    elif cmd == 'update':
        return handle_update(parts, task_manager)
    elif cmd == 'delete':
        return handle_delete(parts, task_manager)
    elif cmd == 'complete':
        return handle_complete(parts, task_manager)
    elif cmd == 'help':
        return show_help()
    elif cmd == 'exit':
        return "Goodbye!"
    else:
        return f"Unknown command: {cmd}. Type 'help' for available commands."


def show_help() -> str:
    """Displays the help menu with aligned formatting."""
    help_text = "\n"  # Blank line before help menu
    help_text += "add <title> [description]".ljust(35) + "- Add a new task\n"
    help_text += "delete <id>".ljust(35) + "- Delete a task by ID\n"
    help_text += "update <id> [title] [desc]".ljust(35) + "- Update a task's title and/or description\n"
    help_text += "list".ljust(35) + "- List all tasks\n"
    help_text += "complete <id>".ljust(35) + "- Mark a task as complete/incomplete\n"
    help_text += "help".ljust(35) + "- Show this help message\n"
    help_text += "exit".ljust(35) + "- Exit the application"
    help_text += "\n"  # Blank line after help menu
    return help_text


def handle_add(parts: list, task_manager: TaskManager) -> str:
    """Parses add command and calls task manager."""
    if len(parts) < 2:
        return "Usage: add <title> [description]"

    title = parts[1]
    description = ' '.join(parts[2:]) if len(parts) > 2 else ""
    return task_manager.add_task(title, description)


def handle_update(parts: list, task_manager: TaskManager) -> str:
    """Parses update command and calls task manager."""
    if len(parts) < 2:
        return "Usage: update <id> [title] [description]"

    try:
        task_id = int(parts[1])

        # If only ID is provided
        if len(parts) == 2:
            return "Usage: update <id> [title] [description]"

        # If we have ID and title
        if len(parts) == 3:
            title = parts[2]
            description = None
        # If we have ID, title, and description
        else:
            title = parts[2]
            description = ' '.join(parts[3:])

        return task_manager.update_task(task_id, title, description)
    except ValueError:
        return "Error: Task ID must be a number"


def handle_delete(parts: list, task_manager: TaskManager) -> str:
    """Parses delete command and calls task manager."""
    if len(parts) < 2:
        return "Usage: delete <id>"

    try:
        task_id = int(parts[1])
        return task_manager.delete_task(task_id)
    except ValueError:
        return "Error: Task ID must be a number"


def handle_complete(parts: list, task_manager: TaskManager) -> str:
    """Parses complete command and calls task manager."""
    if len(parts) < 2:
        return "Usage: complete <id>"

    try:
        task_id = int(parts[1])
        return task_manager.complete_task(task_id)
    except ValueError:
        return "Error: Task ID must be a number"


if __name__ == "__main__":
    main()