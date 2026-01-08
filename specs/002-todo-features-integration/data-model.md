# Data Model: Enhanced Todo App

## Updated Task Model

The Task model extends the existing model with additional properties to support new features:

```python
from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime
from enum import Enum

class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class RecurrencePattern(Enum):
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
```

## Validation Rules

1. **Priority**: Must be one of LOW, MEDIUM, or HIGH
2. **Tags**: Must be a list of strings, each with length > 0
3. **Due Date**: If set, must be a valid future date (unless overridden for past due dates)
4. **Recurrence Pattern**: If set, must be one of the defined patterns
5. **Title**: Cannot be empty (existing validation)
6. **ID**: Must be unique across all tasks (existing validation)

## State Transitions

1. **Creation**: 
   - `id` assigned automatically
   - `created_at` set to current time
   - `completed` set to False
   - `tags` initialized as empty list if None
   - `created_at` initialized to current time if None

2. **Completion**:
   - `completed` toggled to True
   - `completed_at` set to current time

3. **Reopening**:
   - `completed` toggled to False
   - `completed_at` set to None

4. **Recurring Task Completion**:
   - Current instance marked as completed
   - New instance created based on recurrence pattern
   - New instance gets next available ID
   - New instance copies all properties except ID, creation/completion times

## Relationships

- Task has a one-to-many relationship with tags (one task can have multiple tags)
- Task has an optional relationship with due dates (one task can have zero or one due date)
- Task has an optional relationship with recurrence patterns (one task can have zero or one recurrence pattern)