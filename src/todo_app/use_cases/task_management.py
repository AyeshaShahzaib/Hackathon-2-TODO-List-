"""
This module contains the core business logic (use cases) for the application.
"""
from typing import List, Union

from todo_app.domain.task import Task
from todo_app.repository.in_memory_repository import InMemoryRepository


def add_task(repo: InMemoryRepository, description: str) -> Union[Task, str]:
    """
    Use case for adding a new task.

    Args:
        repo: The repository to use for data access.
        description: The description of the task.

    Returns:
        The created Task object or an error message string.
    """
    if not description or not description.strip():
        return "Error: Task description cannot be empty."
    return repo.add(description)


def view_tasks(repo: InMemoryRepository) -> List[Task]:
    """
    Use case for viewing all tasks.

    Args:
        repo: The repository to use for data access.

    Returns:
        A list of all tasks.
    """
    return repo.get_all()


def update_task(repo: InMemoryRepository, task_id: int, new_description: str) -> Union[Task, str]:
    """
    Use case for updating a task's description.

    Args:
        repo: The repository to use for data access.
        task_id: The ID of the task to update.
        new_description: The new description.

    Returns:
        The updated Task object or an error message string.
    """
    if not new_description or not new_description.strip():
        return "Error: Task description cannot be empty."
    
    task = repo.get(task_id)
    if not task:
        return f"Error: Task with ID {task_id} not found."

    return repo.update(task_id, new_description)


def delete_task(repo: InMemoryRepository, task_id: int) -> Union[bool, str]:
    """
    Use case for deleting a task.

    Args:
        repo: The repository to use for data access.
        task_id: The ID of the task to delete.

    Returns:
        True if successful, or an error message string.
    """
    task = repo.get(task_id)
    if not task:
        return f"Error: Task with ID {task_id} not found."
    
    repo.delete(task_id)
    return True


def complete_task(repo: InMemoryRepository, task_id: int) -> Union[Task, str]:
    """
    Use case for marking a task as complete.

    Args:
        repo: The repository to use for data access.
        task_id: The ID of the task to complete.

    Returns:
        The updated Task object or an error/info message string.
    """
    task = repo.get(task_id)
    if not task:
        return f"Error: Task with ID {task_id} not found."

    if task.status == 'complete':
        return f"Task {task_id} is already marked as complete."

    return repo.update_status(task_id, 'complete')
