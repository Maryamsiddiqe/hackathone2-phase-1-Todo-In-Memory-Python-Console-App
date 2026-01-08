#!/usr/bin/env python3
"""
Simple test to check imports and basic functionality.
"""

try:
    from src.task_manager import TaskManager
    from src.models import Priority
    print("Imports successful")
    
    # Create a task manager instance
    tm = TaskManager()
    print("TaskManager created successfully")
    
    # Add a simple task
    result = tm.add_task("Test task", "This is a test", Priority.HIGH)
    print(f"Task added: {result}")
    
    # View tasks
    result = tm.view_tasks()
    print(f"Tasks: {result}")
    
    print("Basic test completed successfully")
    
except Exception as e:
    print(f"Error occurred: {e}")
    import traceback
    traceback.print_exc()