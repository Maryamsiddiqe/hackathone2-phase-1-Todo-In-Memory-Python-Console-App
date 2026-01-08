#!/usr/bin/env python3
"""
Simple test script to verify the enhanced todo application functionality.
"""

from src.task_manager import TaskManager
from src.models import Priority, RecurrencePattern
from datetime import datetime, timedelta


def test_basic_functionality():
    """Test basic functionality of the enhanced todo app."""
    print("Testing basic functionality...")
    tm = TaskManager()
    
    # Test adding a task with priority
    result = tm.add_task("Test task", "This is a test", Priority.HIGH)
    print(f"Add task result: {result}")
    
    # Test viewing tasks
    result = tm.view_tasks()
    print(f"View tasks result: {result}")
    
    # Test adding tags
    result = tm.add_tags(1, ["test", "important"])
    print(f"Add tags result: {result}")
    
    # Test viewing tasks again to see tags
    result = tm.view_tasks()
    print(f"View tasks with tags result: {result}")
    
    # Test setting due date
    due_date = datetime.now() + timedelta(days=7)
    result = tm.set_due_date(1, due_date)
    print(f"Set due date result: {result}")
    
    # Test viewing tasks again to see due date
    result = tm.view_tasks()
    print(f"View tasks with due date result: {result}")
    
    # Test search functionality
    result = tm.search_tasks("test")
    print(f"Search result: {result}")
    
    # Test filter by priority
    result = tm.filter_tasks("priority", "high")
    print(f"Filter by priority result: {result}")
    
    # Test sort by priority
    result = tm.sort_tasks("priority")
    print(f"Sort by priority result: {result}")
    
    # Test marking as complete
    result = tm.complete_task(1)
    print(f"Complete task result: {result}")
    
    # Test viewing tasks to see completion status
    result = tm.view_tasks()
    print(f"View tasks after completion: {result}")
    
    print("Basic functionality test completed.")


if __name__ == "__main__":
    test_basic_functionality()