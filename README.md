# ✅ Todo CLI

Simple command-line todo list manager.

## Features

- Add, list, complete, delete tasks
- Priority levels
- Due dates
- Categories/Tags
- JSON file storage

## Installation

```bash
git clone https://github.com/username/todo-cli.git
cd todo-cli
pip install -r requirements.txt
```

## Usage

```bash
# Add task
python todo.py add "Buy groceries"

# Add with priority
python todo.py add "Finish project" --priority high --due tomorrow

# List tasks
python todo.py list
python todo.py list --pending
python todo.py list --completed

# Mark done
python todo.py done 1

# Delete task
python todo.py delete 1

# Clear all
python todo.py clear
```

## Options

```
list    Show tasks (--pending, --completed, --all)
add     Add new task (--priority, --due, --category)
done    Mark task as done (by ID)
delete  Delete task (by ID)
edit    Edit task (--title, --priority, --due)
clear   Clear all tasks (--completed)
```
