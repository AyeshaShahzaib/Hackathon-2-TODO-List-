"""
This module provides an in-memory repository for storing and managing tasks.
"""
from typing import Dict, List, Optional

from todo_app.domain.task import Task


class InMemoryRepository:
    """Manages the lifecycle and storage of Task objects in memory."""

    def __init__(self):
        """Initializes the in-memory repository."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def _generate_next_id(self) -> int:
        """Generates a new unique ID for a task."""
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def add(self, description: str) -> Task:
        """
        Adds a new task to the repository.

        Args:
            description: The description of the task.

        Returns:
            The newly created Task object.
        """
        new_id = self._generate_next_id()
        task = Task(id=new_id, description=description, status='incomplete')
        self._tasks[new_id] = task
        return task

    def get(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a task by its ID.

        Args:
            task_id: The ID of the task to retrieve.

        Returns:
            The Task object if found, otherwise None.
        """
        return self._tasks.get(task_id)

    def get_all(self) -> List[Task]:
        """
        Retrieves all tasks, sorted by ID.

        Returns:
            A list of all Task objects.
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def update(self, task_id: int, new_description: str) -> Optional[Task]:
        """
        Updates the description of an existing task.

        Args:
            task_id: The ID of the task to update.
            new_description: The new description for the task.

        Returns:
            The updated Task object if found, otherwise None.
        """
        task = self.get(task_id)
        if task:
            task.description = new_description
            return task
        return None

    def delete(self, task_id: int) -> bool:
        """
        Deletes a task from the repository.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            True if the task was deleted successfully, False otherwise.
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def update_status(self, task_id: int, status: str) -> Optional[Task]:
        """
        Updates the status of an existing task.

        Args:
            task_id: The ID of the task to update.
            status: The new status for the task.

        Returns:
            The updated Task object if found, otherwise None.
        """
        task = self.get(task_id)
        if task:
            task.status = status
            return task
        return None
