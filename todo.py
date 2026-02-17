#!/usr/bin/env python3
"""Todo CLI - Simple command-line todo list manager."""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path

DB_FILE = "todos.json"

def load_todos() -> list:
    """Load todos from file."""
    if os.path.exists(DB_FILE):
        with open(DB_FILE) as f:
            return json.load(f)
    return []

def save_todos(todos: list):
    """Save todos to file."""
    with open(DB_FILE, 'w') as f:
        json.dump(todos, f, indent=2)

def add_todo(title: str, priority: str = "medium", due: str = None, category: str = None):
    """Add new todo."""
    todos = load_todos()
    todo = {
        "id": len(todos) + 1,
        "title": title,
        "completed": False,
        "priority": priority,
        "category": category,
        "due": due,
        "created": datetime.now().isoformat()
    }
    todos.append(todo)
    save_todos(todos)
    print(f"✅ Added: {title}")

def list_todos(show: str = "all"):
    """List todos."""
    todos = load_todos()
    
    if not todos:
        print("\n📝 No tasks yet!")
        return
    
    filtered = [t for t in todos if not t["completed"]] if show == "pending" else \
               [t for t in todos if t["completed"]] if show == "completed" else todos
    
    print(f"\n📝 Tasks ({len(filtered)}/{len(todos)}):")
    print("-" * 50)
    
    priority_colors = {"high": "🔴", "medium": "🟡", "low": "🟢"}
    
    for t in filtered:
        status = "✅" if t["completed"] else "  "
        priority = priority_colors.get(t["priority"], "🟢")
        due = f" (due: {t['due']})" if t.get('due') else ""
        cat = f" [{t.get('category', 'general')}]" if t.get('category') else ""
        print(f"{status} {t['id']}. {priority} {t['title']}{due}{cat}")

def done_todo(todo_id: int):
    """Mark todo as done."""
    todos = load_todos()
    for t in todos:
        if t["id"] == todo_id:
            t["completed"] = True
            save_todos(todos)
            print(f"✅ Completed: {t['title']}")
            return
    print(f"❌ Task not found: {todo_id}")

def delete_todo(todo_id: int):
    """Delete todo."""
    todos = load_todos()
    todos = [t for t in todos if t["id"] != todo_id]
    save_todos(todos)
    print(f"🗑️  Deleted task {todo_id}")

def clear_todos(completed_only: bool = False):
    """Clear todos."""
    if completed_only:
        todos = [t for t in load_todos() if not t["completed"]]
        print(f"🗑️  Cleared {len(load_todos()) - len(todos)} completed tasks")
    else:
        todos = []
        print("🗑️  Cleared all tasks")
    save_todos(todos)

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Todo CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    add_parser = subparsers.add_parser("add", help="Add task")
    add_parser.add_argument("title", help="Task title")
    add_parser.add_argument("--priority", choices=["high", "medium", "low"], default="medium")
    add_parser.add_argument("--due", help="Due date")
    add_parser.add_argument("--category", "-c", help="Category")
    
    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument("--pending", action="store_true")
    list_parser.add_argument("--completed", action="store_true")
    
    subparsers.add_parser("done", help="Mark done").add_argument("id", type=int, help="Task ID")
    subparsers.add_parser("delete", help="Delete task").add_argument("id", type=int, help="Task ID")
    clear_parser = subparsers.add_parser("clear", help="Clear tasks")
    clear_parser.add_argument("--completed", action="store_true", help="Clear completed only")
    
    args = parser.parse_args()
    
    if args.command == "add":
        add_todo(args.title, args.priority, args.due, args.category)
    elif args.command == "list":
        show = "completed" if args.completed else "pending" if args.pending else "all"
        list_todos(show)
    elif args.command == "done":
        done_todo(args.id)
    elif args.command == "delete":
        delete_todo(args.id)
    elif args.command == "clear":
        clear_todos(args.completed)
