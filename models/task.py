"""
Task Model - Data Entity

This module contains the Task class that represents a single todo item
with an ID, description, and completion status.
"""


class Task:
    """Represents a single todo item with an ID, description, and completion status."""

    def __init__(self, task_id, description):
        """
        Initialize a new Task.

        Args:
            task_id (int): The unique identifier for the task
            description (str): The task description
        """
        self.id = task_id
        self.description = description
        self.completed = False

    def mark_complete(self):
        """Mark the task as complete."""
        self.completed = True

    def mark_incomplete(self):
        """Mark the task as incomplete."""
        self.completed = False

    def update_description(self, new_description):
        """
        Update the task description.

        Args:
            new_description (str): The new description for the task
        """
        self.description = new_description

    def to_string(self):
        """
        Get a string representation of the task.

        Returns:
            str: Formatted string representation of the task
        """
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}. {self.description}"

    def __repr__(self):
        """
        Get a string representation for debugging purposes.

        Returns:
            str: String representation of the task for debugging
        """
        return f"Task(id={self.id}, description='{self.description}', completed={self.completed})"