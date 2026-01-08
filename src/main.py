"""
Main module for the Todo Console App.

This module contains the CLI loop and command parsing logic.
"""
import sys
from task_manager import TaskManager
from models import Priority, RecurrencePattern
from datetime import datetime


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
        return handle_list(parts, task_manager)
    elif cmd == 'update':
        return handle_update(parts, task_manager)
    elif cmd == 'delete':
        return handle_delete(parts, task_manager)
    elif cmd == 'complete':
        return handle_complete(parts, task_manager)
    elif cmd == 'tag':
        return handle_tag(parts, task_manager)
    elif cmd == 'due':
        return handle_due(parts, task_manager)
    elif cmd == 'recur':
        return handle_recur(parts, task_manager)
    elif cmd == 'search':
        return handle_search(parts, task_manager)
    elif cmd == 'filter':
        return handle_filter(parts, task_manager)
    elif cmd == 'sort':
        return handle_sort(parts, task_manager)
    elif cmd == 'help':
        return show_help()
    elif cmd == 'exit':
        return "Goodbye!"
    else:
        return f"Unknown command: {cmd}. Type 'help' for available commands."


def show_help() -> str:
    """Displays the help menu with aligned formatting."""
    help_text = "\n"  # Blank line before help menu
    help_text += "add <title> [description] [priority]".ljust(35) + "- Add a new task\n"
    help_text += "tag <id> <tag1> [tag2]...".ljust(35) + "- Add tags to a task\n"
    help_text += "due <id> <YYYY-MM-DD>".ljust(35) + "- Set due date for a task\n"
    help_text += "recur <id> <pattern>".ljust(35) + "- Set recurrence pattern for a task\n"
    help_text += "search <query>".ljust(35) + "- Search tasks by content\n"
    help_text += "filter <category> <value>".ljust(35) + "- Filter tasks by criteria\n"
    help_text += "sort <criteria>".ljust(35) + "- Sort tasks by criteria\n"
    help_text += "list [all|complete|incomplete]".ljust(35) + "- List tasks with optional filter\n"
    help_text += "update <id> [title] [desc] [priority]".ljust(35) + "- Update a task's details\n"
    help_text += "delete <id>".ljust(35) + "- Delete a task by ID\n"
    help_text += "complete <id>".ljust(35) + "- Mark a task as complete/incomplete\n"
    help_text += "help".ljust(35) + "- Show this help message\n"
    help_text += "exit".ljust(35) + "- Exit the application"
    help_text += "\n"  # Blank line after help menu
    return help_text


def handle_add(parts: list, task_manager: TaskManager) -> str:
    """Parses add command and calls task manager."""
    if len(parts) < 2:
        return "Usage: add <title> [description] [priority]"

    title = parts[1]

    # Check if there's a description and priority
    description = ""
    priority = None

    if len(parts) >= 3:
        # Check if the last part is a priority
        last_part = parts[-1].lower()
        if last_part in ['low', 'medium', 'high']:
            priority_str = parts.pop()  # Remove priority from parts
            if priority_str == 'low':
                priority = Priority.LOW
            elif priority_str == 'medium':
                priority = Priority.MEDIUM
            elif priority_str == 'high':
                priority = Priority.HIGH
        else:
            priority = Priority.MEDIUM  # Default priority

    # Join remaining parts as description
    if len(parts) > 2:
        description = ' '.join(parts[2:])

    return task_manager.add_task(title, description, priority)


def handle_list(parts: list, task_manager: TaskManager) -> str:
    """Parses list command with optional filtering."""
    if len(parts) == 1:
        # Default behavior - show all tasks
        return task_manager.view_tasks()
    elif len(parts) == 2:
        option = parts[1].lower()
        if option == 'all':
            return task_manager.view_tasks()
        elif option == 'complete':
            # Filter to show only completed tasks
            return task_manager.filter_tasks('completed', 'true')
        elif option == 'incomplete':
            # Filter to show only incomplete tasks
            return task_manager.filter_tasks('completed', 'false')
        else:
            return f"Error: Invalid option '{option}'. Use 'all', 'complete', or 'incomplete'."
    else:
        return "Usage: list [all|complete|incomplete]"


def handle_update(parts: list, task_manager: TaskManager) -> str:
    """Parses update command and calls task manager."""
    if len(parts) < 2:
        return "Usage: update <id> [title] [description] [priority]"

    try:
        task_id = int(parts[1])

        # If only ID is provided
        if len(parts) == 2:
            return "Usage: update <id> [title] [description] [priority]"

        # Extract title, description, and priority
        title = None
        description = None
        priority = None

        if len(parts) >= 3:
            title = parts[2]

        if len(parts) >= 4:
            # Check if the last part is a priority
            last_part = parts[-1].lower()
            if last_part in ['low', 'medium', 'high']:
                priority_str = parts.pop()  # Remove priority from parts
                if priority_str == 'low':
                    priority = Priority.LOW
                elif priority_str == 'medium':
                    priority = Priority.MEDIUM
                elif priority_str == 'high':
                    priority = Priority.HIGH

            # Join remaining parts as description
            if len(parts) > 3:
                description = ' '.join(parts[3:])

        return task_manager.update_task(task_id, title, description, priority)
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


def handle_tag(parts: list, task_manager: TaskManager) -> str:
    """Parses tag command and calls task manager."""
    if len(parts) < 3:
        return "Usage: tag <id> <tag1> [tag2] [tag3]..."

    try:
        task_id = int(parts[1])
        tags = parts[2:]  # All remaining parts are tags
        return task_manager.add_tags(task_id, tags)
    except ValueError:
        return "Error: Task ID must be a number"


def handle_due(parts: list, task_manager: TaskManager) -> str:
    """Parses due command and calls task manager."""
    if len(parts) != 3:
        return "Usage: due <id> <YYYY-MM-DD>"

    try:
        task_id = int(parts[1])
        date_str = parts[2]
        # Parse the date string
        due_date = datetime.strptime(date_str, "%Y-%m-%d")
        return task_manager.set_due_date(task_id, due_date)
    except ValueError:
        return "Error: Invalid date format. Use YYYY-MM-DD"


def handle_recur(parts: list, task_manager: TaskManager) -> str:
    """Parses recur command and calls task manager."""
    if len(parts) != 3:
        return "Usage: recur <id> <pattern>"

    try:
        task_id = int(parts[1])
        pattern_str = parts[2].lower()

        if pattern_str == 'daily':
            pattern = RecurrencePattern.DAILY
        elif pattern_str == 'weekly':
            pattern = RecurrencePattern.WEEKLY
        elif pattern_str == 'monthly':
            pattern = RecurrencePattern.MONTHLY
        elif pattern_str == 'yearly':
            pattern = RecurrencePattern.YEARLY
        else:
            return "Error: Invalid recurrence pattern. Use daily, weekly, monthly, or yearly"

        return task_manager.set_recurrence(task_id, pattern)
    except ValueError:
        return "Error: Task ID must be a number"


def handle_search(parts: list, task_manager: TaskManager) -> str:
    """Parses search command and calls task manager."""
    if len(parts) < 2:
        return "Usage: search <query>"

    query = ' '.join(parts[1:])
    return task_manager.search_tasks(query)


def handle_filter(parts: list, task_manager: TaskManager) -> str:
    """Parses filter command and calls task manager."""
    if len(parts) != 3:
        return "Usage: filter <category> <value>"

    category = parts[1].lower()
    value = parts[2].lower()

    return task_manager.filter_tasks(category, value)


def handle_sort(parts: list, task_manager: TaskManager) -> str:
    """Parses sort command and calls task manager."""
    if len(parts) != 2:
        return "Usage: sort <criteria>"

    criteria = parts[1].lower()
    return task_manager.sort_tasks(criteria)


if __name__ == "__main__":
    main()