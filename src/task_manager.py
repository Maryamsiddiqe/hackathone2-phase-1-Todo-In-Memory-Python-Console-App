"""
Task Manager for the Todo Console App.

This module handles all task operations and business logic.
"""
from typing import List
from models import TaskList, Task


class TaskManager:
    """Handles all task operations and business logic."""
    def __init__(self):
        self.task_list = TaskList()

    def add_task(self, title: str, description: str) -> str:
        """Adds a new task and returns success message."""
        try:
            task = self.task_list.add_task(title, description)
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
            result_lines.append(f"{task.id} {status} {task.title} - {task.description}")
        
        return "\n".join(result_lines)

    def update_task(self, task_id: int, title: str = None, description: str = None) -> str:
        """Updates task and returns appropriate message."""
        try:
            success = self.task_list.update_task(task_id, title, description)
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
            return f"Task #{task_id} marked as {status}"
        else:
            return f"Error: Task with ID {task_id} not found"