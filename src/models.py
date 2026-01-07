"""
Models for the Todo Console App.

This module contains the data classes used in the application.
"""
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
        """Creates and adds a new task with auto-assigned ID."""
        if not title.strip():
            raise ValueError("Title cannot be empty")
        
        task = Task(id=self._next_id, title=title.strip(), description=description.strip())
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task:
        """Retrieves a task by ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} not found")

    def get_all_tasks(self) -> List[Task]:
        """Returns all tasks."""
        return self._tasks.copy()

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """Updates task details by ID."""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                if title is not None:
                    if not title.strip():
                        raise ValueError("Title cannot be empty")
                    self._tasks[i].title = title.strip()
                if description is not None:
                    self._tasks[i].description = description.strip()
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by ID."""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def toggle_task_status(self, task_id: int) -> bool:
        """Toggles completion status of a task."""
        for task in self._tasks:
            if task.id == task_id:
                task.completed = not task.completed
                return True
        return False