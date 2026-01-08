"""
Task Manager for the Todo Console App.

This module handles all task operations and business logic.
"""
from typing import List, Optional
from models import TaskList, Task, Priority, RecurrencePattern
from datetime import datetime, timedelta
import calendar


class TaskManager:
    """Handles all task operations and business logic."""
    def __init__(self):
        self.task_list = TaskList()

    def add_task(self, title: str, description: str, priority: Priority = Priority.MEDIUM,
                 tags: List[str] = None, due_date: Optional[datetime] = None,
                 recurrence_pattern: Optional[RecurrencePattern] = None) -> str:
        """Adds a new task and returns success message."""
        try:
            task = self.task_list.add_task(title, description, priority, tags, due_date, recurrence_pattern)
            return f"Added task #{task.id}: {task.title} - {task.description}"
        except ValueError as e:
            return f"Error: {str(e)}"

    def view_tasks(self) -> str:
        """Returns formatted string of all tasks."""
        tasks = self.task_list.get_all_tasks()
        if not tasks:
            return "No tasks found"

        result_lines = []
        for task in tasks:
            status = "[X]" if task.completed else "[ ]"
            priority_indicator = f" ({task.priority.value})" if task.priority else ""
            tags_indicator = f" [{', '.join(task.tags)}]" if task.tags else ""
            result_lines.append(f"{task.id} {status} {task.title}{priority_indicator}{tags_indicator} - {task.description}")

        return "\n".join(result_lines)

    def update_task(self, task_id: int, title: str = None, description: str = None,
                    priority: Priority = None, tags: List[str] = None,
                    due_date: Optional[datetime] = None,
                    recurrence_pattern: Optional[RecurrencePattern] = None) -> str:
        """Updates task and returns appropriate message."""
        try:
            success = self.task_list.update_task(task_id, title, description, priority, tags, due_date, recurrence_pattern)
            if success:
                return f"Task #{task_id} updated successfully"
            else:
                return f"Error: Task with ID {task_id} not found"
        except ValueError as e:
            return f"Error: {str(e)}"

    def delete_task(self, task_id: int) -> str:
        """Deletes task and returns appropriate message."""
        success = self.task_list.delete_task(task_id)
        if success:
            return f"Task #{task_id} deleted successfully"
        else:
            return f"Error: Task with ID {task_id} not found"

    def complete_task(self, task_id: int) -> str:
        """Toggles task completion status and returns appropriate message."""
        success = self.task_list.toggle_task_status(task_id)
        if success:
            task = self.task_list.get_task(task_id)
            status = "complete" if task.completed else "incomplete"

            # If the task is recurring, create a new instance based on the recurrence pattern
            if task.recurrence_pattern:
                new_task = self.create_next_instance(task)
                return f"Task #{task_id} marked as {status}. New recurring instance created as task #{new_task.id}."
            else:
                return f"Task #{task_id} marked as {status}"
        else:
            return f"Error: Task with ID {task_id} not found"

    def create_next_instance(self, task: Task) -> Task:
        """Creates a new instance of a recurring task based on its recurrence pattern."""
        # Calculate the next due date based on the recurrence pattern
        next_due_date = self.calculate_next_due_date(task.due_date, task.recurrence_pattern)

        # Copy the task properties but reset completion status and update creation time
        new_task = Task(
            id=self.task_list._next_id,
            title=task.title,
            description=task.description,
            completed=False,
            priority=task.priority,
            tags=task.tags.copy() if task.tags else [],
            due_date=next_due_date,
            recurrence_pattern=task.recurrence_pattern,
            created_at=datetime.now(),
            completed_at=None
        )

        # Add the new task to the list
        self.task_list._tasks.append(new_task)
        self.task_list._next_id += 1

        return new_task

    def calculate_next_due_date(self, current_due_date: Optional[datetime],
                              recurrence_pattern: Optional[RecurrencePattern]) -> Optional[datetime]:
        """Calculates the next due date based on the current due date and recurrence pattern."""
        if current_due_date is None or recurrence_pattern is None:
            return current_due_date

        if recurrence_pattern == RecurrencePattern.DAILY:
            return current_due_date + timedelta(days=1)
        elif recurrence_pattern == RecurrencePattern.WEEKLY:
            return current_due_date + timedelta(weeks=1)
        elif recurrence_pattern == RecurrencePattern.MONTHLY:
            # For monthly recurrence, we'll add approximately one month
            # This is a simplified approach - a more sophisticated implementation
            # would handle month-end dates appropriately
            try:
                next_month = current_due_date.month + 1
                next_year = current_due_date.year
                if next_month > 12:
                    next_month = 1
                    next_year += 1

                # Handle day overflow (e.g., Jan 31 + 1 month should become Feb 28/29)
                max_day = calendar.monthrange(next_year, next_month)[1]
                next_day = min(current_due_date.day, max_day)

                return current_due_date.replace(year=next_year, month=next_month, day=next_day)
            except ValueError:
                # If the date is invalid (e.g., Feb 30), fall back to timedelta approach
                return current_due_date + timedelta(days=30)
        elif recurrence_pattern == RecurrencePattern.YEARLY:
            try:
                # Try to add one year to the same month/day
                next_year = current_due_date.year + 1
                return current_due_date.replace(year=next_year)
            except ValueError:
                # If date doesn't exist in the next year (e.g., Feb 29 on non-leap year),
                # fall back to timedelta approach
                return current_due_date + timedelta(days=365)
        else:
            # Unknown recurrence pattern, return the same due date
            return current_due_date

    def add_tags(self, task_id: int, tags: List[str]) -> str:
        """Adds tags to a task and returns appropriate message."""
        try:
            task = self.task_list.get_task(task_id)
            # Add new tags to existing tags, avoiding duplicates
            for tag in tags:
                if tag not in task.tags:
                    task.tags.append(tag)
            return f"Tags added to task #{task_id} successfully"
        except ValueError as e:
            return f"Error: {str(e)}"

    def set_due_date(self, task_id: int, due_date: datetime) -> str:
        """Sets due date for a task and returns appropriate message."""
        try:
            task = self.task_list.get_task(task_id)
            task.due_date = due_date
            return f"Due date set for task #{task_id} successfully"
        except ValueError as e:
            return f"Error: {str(e)}"

    def set_recurrence(self, task_id: int, recurrence_pattern: RecurrencePattern) -> str:
        """Sets recurrence pattern for a task and returns appropriate message."""
        try:
            task = self.task_list.get_task(task_id)
            task.recurrence_pattern = recurrence_pattern
            return f"Recurrence pattern set for task #{task_id} successfully"
        except ValueError as e:
            return f"Error: {str(e)}"

    def search_tasks(self, query: str) -> str:
        """Searches tasks by content and returns formatted string of matching tasks."""
        if not query:
            return "Error: Query cannot be empty"

        all_tasks = self.task_list.get_all_tasks()
        matching_tasks = []

        for task in all_tasks:
            # Search in title, description, and tags
            if (query.lower() in task.title.lower() or
                query.lower() in task.description.lower() or
                any(query.lower() in tag.lower() for tag in task.tags or [])):
                matching_tasks.append(task)

        if not matching_tasks:
            return "No matching tasks found"

        result_lines = []
        for task in matching_tasks:
            status = "[X]" if task.completed else "[ ]"
            priority_indicator = f" ({task.priority.value})" if task.priority else ""
            tags_indicator = f" [{', '.join(task.tags)}]" if task.tags else ""
            result_lines.append(f"{task.id} {status} {task.title}{priority_indicator}{tags_indicator} - {task.description}")

        return "\n".join(result_lines)

    def filter_tasks(self, category: str, value: str) -> str:
        """Filters tasks based on specified criteria and returns formatted string of filtered tasks."""
        all_tasks = self.task_list.get_all_tasks()
        filtered_tasks = []

        if category == "priority":
            if value == "all":
                filtered_tasks = all_tasks
            else:
                try:
                    priority = Priority(value)
                    filtered_tasks = [task for task in all_tasks if task.priority == priority]
                except ValueError:
                    return f"Error: Invalid priority value. Must be one of: low, medium, high, all"
        elif category == "tag":
            filtered_tasks = [task for task in all_tasks if task.tags and value in task.tags]
        elif category == "completed":
            if value == "true":
                filtered_tasks = [task for task in all_tasks if task.completed]
            elif value == "false":
                filtered_tasks = [task for task in all_tasks if not task.completed]
            elif value == "all":
                filtered_tasks = all_tasks
            else:
                return f"Error: Invalid completed value. Must be one of: true, false, all"
        elif category == "due":
            # For simplicity, just filter by whether due date exists
            if value == "all":
                filtered_tasks = all_tasks
            elif value == "none":
                filtered_tasks = [task for task in all_tasks if task.due_date is None]
            else:
                # For other due date filters like "overdue", "upcoming", we'd need more complex logic
                # For now, just filter by whether due date exists
                filtered_tasks = [task for task in all_tasks if task.due_date is not None]
        else:
            return f"Error: Invalid filter category. Must be one of: priority, tag, due, completed"

        if not filtered_tasks:
            return "No matching tasks found"

        result_lines = []
        for task in filtered_tasks:
            status = "[X]" if task.completed else "[ ]"
            priority_indicator = f" ({task.priority.value})" if task.priority else ""
            tags_indicator = f" [{', '.join(task.tags)}]" if task.tags else ""
            result_lines.append(f"{task.id} {status} {task.title}{priority_indicator}{tags_indicator} - {task.description}")

        return "\n".join(result_lines)

    def sort_tasks(self, criteria: str) -> str:
        """Sorts tasks based on specified criteria and returns formatted string of sorted tasks."""
        all_tasks = self.task_list.get_all_tasks()

        if criteria == "priority":
            # Sort by priority (HIGH, MEDIUM, LOW)
            priority_order = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
            sorted_tasks = sorted(all_tasks, key=lambda task: priority_order[task.priority])
        elif criteria == "title":
            sorted_tasks = sorted(all_tasks, key=lambda task: task.title.lower())
        elif criteria == "completed":
            # Sort by completion status (incomplete first)
            sorted_tasks = sorted(all_tasks, key=lambda task: task.completed)
        elif criteria == "created_at":
            sorted_tasks = sorted(all_tasks, key=lambda task: task.created_at or datetime.min)
        else:
            # For other criteria like due_date, we'd need more complex logic
            # For now, default to sorting by title
            sorted_tasks = sorted(all_tasks, key=lambda task: task.title.lower())

        if not sorted_tasks:
            return "No tasks found"

        result_lines = []
        for task in sorted_tasks:
            status = "[X]" if task.completed else "[ ]"
            priority_indicator = f" ({task.priority.value})" if task.priority else ""
            tags_indicator = f" [{', '.join(task.tags)}]" if task.tags else ""
            result_lines.append(f"{task.id} {status} {task.title}{priority_indicator}{tags_indicator} - {task.description}")

        return "\n".join(result_lines)