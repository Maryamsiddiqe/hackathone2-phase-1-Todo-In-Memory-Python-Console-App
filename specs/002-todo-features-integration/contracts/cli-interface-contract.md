# API Contracts: Enhanced Todo App CLI Interface

## Overview
This document defines the CLI interface contracts for the enhanced Todo Console App, specifying the commands, parameters, and expected behaviors for all new features.

## Extended Task Creation

### Command: `add`
**Description**: Creates a new task with optional priority
**Syntax**: `add <title> [description] [priority]`
**Parameters**:
- `<title>`: Required string, task title (cannot be empty)
- `[description]`: Optional string, task description
- `[priority]`: Optional string, priority level (low, medium, high; defaults to medium)
**Return**: String message indicating success or error
**Validation**:
- Title cannot be empty
- Priority must be one of: low, medium, high
**Examples**:
```
add "Buy groceries" "Milk, bread, eggs" medium
add "Team meeting" high
```

## Task Tagging

### Command: `tag`
**Description**: Adds tags to an existing task
**Syntax**: `tag <id> <tag1> [tag2] [tag3]...`
**Parameters**:
- `<id>`: Required integer, task ID
- `<tag1>...`: Required/optional strings, tags to add to the task
**Return**: String message indicating success or error
**Validation**:
- Task ID must exist
- Tags must be non-empty strings
**Examples**:
```
tag 1 work urgent
tag 2 personal health
```

## Due Date Management

### Command: `due`
**Description**: Sets a due date for a task
**Syntax**: `due <id> <YYYY-MM-DD>`
**Parameters**:
- `<id>`: Required integer, task ID
- `<YYYY-MM-DD>`: Required string, due date in ISO format
**Return**: String message indicating success or error
**Validation**:
- Task ID must exist
- Date must be in valid YYYY-MM-DD format
**Examples**:
```
due 1 2026-01-15
due 2 2026-12-31
```

## Recurring Tasks

### Command: `recur`
**Description**: Makes a task recurring with specified pattern
**Syntax**: `recur <id> <pattern>`
**Parameters**:
- `<id>`: Required integer, task ID
- `<pattern>`: Required string, recurrence pattern (daily, weekly, monthly, yearly)
**Return**: String message indicating success or error
**Validation**:
- Task ID must exist
- Pattern must be one of: daily, weekly, monthly, yearly
**Examples**:
```
recur 3 weekly
recur 4 monthly
```

## Search Functionality

### Command: `search`
**Description**: Searches tasks by content (title, description, tags)
**Syntax**: `search <query>`
**Parameters**:
- `<query>`: Required string, search term
**Return**: Formatted string of matching tasks or "No matching tasks found"
**Validation**:
- Query cannot be empty
**Examples**:
```
search "project"
search "meeting"
```

## Filter Functionality

### Command: `filter`
**Description**: Filters tasks based on specified criteria
**Syntax**: `filter <category> <value>`
**Parameters**:
- `<category>`: Required string, filter category (priority, tag, due, completed)
- `<value>`: Required string, filter value depending on category
**Return**: Formatted string of filtered tasks or "No matching tasks found"
**Validation**:
- Category must be one of: priority, tag, due, completed
- Value must be valid for the category:
  - priority: low, medium, high, all
  - tag: any tag string
  - due: overdue, upcoming, all, none
  - completed: true, false, all
**Examples**:
```
filter priority high
filter tag work
filter due upcoming
filter completed false
```

## Sort Functionality

### Command: `sort`
**Description**: Sorts tasks based on specified criteria
**Syntax**: `sort <criteria>`
**Parameters**:
- `<criteria>`: Required string, sort criteria
**Return**: Formatted string of sorted tasks
**Validation**:
- Criteria must be one of: priority, due_date, created_at, completed, title
**Examples**:
```
sort priority
sort due_date
sort title
```

## Enhanced List Functionality

### Command: `list`
**Description**: Displays tasks with optional filtering
**Syntax**: `list [option]`
**Parameters**:
- `[option]`: Optional string, filtering option (all, complete, incomplete)
**Return**: Formatted string of tasks or "No tasks found"
**Validation**:
- Option must be one of: all, complete, incomplete (defaults to all if omitted)
**Examples**:
```
list
list all
list complete
list incomplete
```

## Enhanced Complete Functionality

### Command: `complete`
**Description**: Marks a task as complete, creates new instance if recurring
**Syntax**: `complete <id>`
**Parameters**:
- `<id>`: Required integer, task ID
**Return**: String message indicating success or error
**Validation**:
- Task ID must exist
**Behavior**:
- If task is recurring, creates a new instance based on recurrence pattern
- Updates completion status and timestamp
**Examples**:
```
complete 1
```

## Help Command Update

### Command: `help`
**Description**: Displays help information including new commands
**Syntax**: `help`
**Return**: Formatted string with all available commands and descriptions
**Behavior**:
- Shows both original and new commands
- Includes usage examples for new features