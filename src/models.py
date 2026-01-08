"""
Models for the Todo Console App.

This module contains the data classes used in the application.
"""
from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime
from enum import Enum


class Priority(Enum):
    """Priority levels for tasks."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class RecurrencePattern(Enum):
    """Recurrence patterns for recurring tasks."""
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    YEARLY = "yearly"


@dataclass
class Task:
    """Represents a single todo item with enhanced properties."""
    id: int
    title: str
    description: str
    completed: bool = False
    # New properties for enhanced functionality
    priority: Priority = Priority.MEDIUM
    tags: List[str] = None  # Initialize as empty list in constructor
    due_date: Optional[datetime] = None
    recurrence_pattern: Optional[RecurrencePattern] = None
    created_at: datetime = None  # Initialize to current time in constructor
    completed_at: Optional[datetime] = None


class TaskList:
    """Manages a collection of tasks."""
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str, priority: Priority = Priority.MEDIUM,
                 tags: List[str] = None, due_date: Optional[datetime] = None,
                 recurrence_pattern: Optional[RecurrencePattern] = None) -> Task:
        """Creates and adds a new task with auto-assigned ID."""
        if not title.strip():
            raise ValueError("Title cannot be empty")

        # Initialize tags as empty list if None
        if tags is None:
            tags = []

        # Set creation time
        created_at = datetime.now()

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip(),
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurrence_pattern=recurrence_pattern,
            created_at=created_at
        )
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

    def update_task(self, task_id: int, title: str = None, description: str = None,
                    priority: Priority = None, tags: List[str] = None,
                    due_date: Optional[datetime] = None,
                    recurrence_pattern: Optional[RecurrencePattern] = None) -> bool:
        """Updates task details by ID."""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                if title is not None:
                    if not title.strip():
                        raise ValueError("Title cannot be empty")
                    self._tasks[i].title = title.strip()
                if description is not None:
                    self._tasks[i].description = description.strip()
                if priority is not None:
                    self._tasks[i].priority = priority
                if tags is not None:
                    self._tasks[i].tags = tags
                if due_date is not None:
                    self._tasks[i].due_date = due_date
                if recurrence_pattern is not None:
                    self._tasks[i].recurrence_pattern = recurrence_pattern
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
                if task.completed:
                    task.completed_at = datetime.now()
                else:
                    task.completed_at = None
                return True
        return False