"""
This module defines the core domain entity for the application, the Task.
"""
from dataclasses import dataclass

@dataclass
class Task:
    """
    Represents a single todo item.
    
    Attributes:
        id: A unique identifier for the task.
        description: The text content of the task.
        status: The current state of the task, e.g., 'incomplete' or 'complete'.
    """
    id: int
    description: str
    status: str
