# Quickstart Guide: Enhanced Todo App Features

## Overview
This guide explains how to use the new features added to the Todo Console App, including priorities, tags, due dates, recurring tasks, search, filter, and sort functionality.

## New Task Properties

### Setting Priority
When adding or updating a task, you can now specify a priority level:
- `add <title> [description] [priority]` - Add a task with priority
- `update <id> [title] [description] [priority]` - Update a task's priority

Priority values: `low`, `medium`, `high`

Examples:
```
> add "Complete project proposal" "Finish the quarterly project proposal" high
> update 1 "Complete project proposal" "Finish the quarterly project proposal" high
```

### Adding Tags
You can add tags to categorize your tasks:
- `tag <id> <tag1> [tag2] [tag3]...` - Add tags to a task

Examples:
```
> tag 1 work urgent
> tag 2 personal health
```

### Setting Due Dates
Set due dates for tasks to track deadlines:
- `due <id> <YYYY-MM-DD>` - Set a due date for a task

Examples:
```
> due 1 2026-01-15
> due 2 2026-02-01
```

### Creating Recurring Tasks
Create tasks that repeat on a schedule:
- `recur <id> <pattern>` - Make a task recurring with pattern: daily, weekly, monthly, yearly

Examples:
```
> recur 3 weekly
> recur 4 monthly
```

## Search and Filter

### Search Tasks
Find tasks by content:
- `search <query>` - Search for tasks containing the query text

Examples:
```
> search "project"
> search "meeting"
```

### Filter Tasks
View tasks based on criteria:
- `filter priority <level>` - Show tasks with specific priority
- `filter tag <tag>` - Show tasks with specific tag
- `filter due <status>` - Show tasks with due dates (overdue, upcoming, all, none)
- `filter completed <status>` - Show completed/incomplete tasks (true, false, all)

Examples:
```
> filter priority high
> filter tag work
> filter due upcoming
> filter completed false
```

## Sort Tasks

Sort your task list in different ways:
- `sort <criteria>` - Sort tasks by criteria: priority, due_date, created_at, completed, title

Examples:
```
> sort priority
> sort due_date
> sort title
```

## View Tasks with New Options

The `list` command now accepts additional options:
- `list` - Show all tasks (original behavior)
- `list all` - Show all tasks (same as above)
- `list incomplete` - Show only incomplete tasks
- `list complete` - Show only completed tasks

## Complete Command Enhancement

The `complete` command now also handles recurring tasks:
- `complete <id>` - Mark a task as complete (creates next instance if recurring)

## Help

Get help with the new commands:
- `help` - Show all commands including new ones

## Example Workflow

1. Add a high-priority task with tags and due date:
   ```
   > add "Prepare presentation" "Prepare slides for team meeting" high
   > tag 5 work urgent
   > due 5 2026-01-10
   ```

2. View all high-priority tasks:
   ```
   > filter priority high
   ```

3. Sort tasks by due date:
   ```
   > sort due_date
   ```

4. Search for work-related tasks:
   ```
   > search work
   ```

5. Mark the task as complete (this will create a new instance if it's recurring):
   ```
   > complete 5
   ```

## Backward Compatibility

All original commands continue to work exactly as before:
- `add <title> [description]`
- `list`
- `update <id> [title] [description]`
- `delete <id>`
- `complete <id>`
- `help`
- `exit`