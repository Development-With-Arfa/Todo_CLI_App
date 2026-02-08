"""
Todo Manager - Business Logic Layer

This module contains the TodoManager class that handles all business logic
for managing tasks in the todo application.
"""

from models.task import Task


class TodoManager:
    """Manages all tasks in the todo application."""

    def __init__(self):
        """Initialize the todo manager with an empty task list and next ID counter."""
        self.tasks = []
        self.next_id = 1

    def add_task(self, description):
        """
        Add a new task with the given description.

        Args:
            description (str): The task description

        Returns:
            Task: The newly created task
        """
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        task = Task(self.next_id, description.strip())
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_next_id(self):
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available task ID
        """
        return self.next_id

    def view_tasks(self):
        """
        Get a list of string representations of all tasks.

        Returns:
            list: List of string representations of tasks
        """
        return [task.to_string() for task in self.tasks]

    def update_task(self, task_id, new_description):
        """
        Update the description of a task with the given ID.

        Args:
            task_id (int): The ID of the task to update
            new_description (str): The new description for the task

        Returns:
            bool: True if the task was updated, False if task was not found
        """
        if not new_description or not new_description.strip():
            raise ValueError("Task description cannot be empty")

        task = self.get_task_by_id(task_id)
        if task:
            task.update_description(new_description.strip())
            return True
        return False

    def delete_task(self, task_id):
        """
        Delete a task with the given ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def mark_task_complete(self, task_id):
        """
        Mark a task with the given ID as complete.

        Args:
            task_id (int): The ID of the task to mark complete

        Returns:
            bool: True if the task was marked complete, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.mark_complete()
            return True
        return False

    def mark_task_incomplete(self, task_id):
        """
        Mark a task with the given ID as incomplete.

        Args:
            task_id (int): The ID of the task to mark incomplete

        Returns:
            bool: True if the task was marked incomplete, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.mark_incomplete()
            return True
        return False

    def get_task_by_id(self, task_id):
        """
        Find and return a task with the given ID.

        Args:
            task_id (int): The ID of the task to find

        Returns:
            Task or None: The task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None