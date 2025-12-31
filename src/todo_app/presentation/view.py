"""
This module handles all presentation logic for the CLI application.
"""
from typing import List
from todo_app.domain.task import Task

def render_task_list(tasks: List[Task]):
    """
    Formats and prints the list of tasks to the console.

    Args:
        tasks: A list of Task objects to render.
    """
    if not tasks:
        print("No tasks to show.")
        return

    print(f"{'ID':<4}| {'Status':<9}| {'Description'}")
    print("-" * 45)
    for task in tasks:
        status_icon = "[X]" if task.status == 'complete' else "[ ]"
        print(f"{task.id:<4}| {status_icon:<9}| {task.description}")

def render_success(message: str):
    """Formats and prints a success message."""
    print(f"Success: {message}")

def render_error(message: str):
    """Formats and prints an error message."""
    # Assumes error messages from use cases are already prefixed with "Error:"
    print(message)

def render_info(message: str):
    """Formats and prints an informational message."""
    print(f"Info: {message}")
