from typing import List, Optional
from src.models.task import Task
from src.repositories.in_memory_task_repository import InMemoryTaskRepository
from datetime import datetime


class TaskService:
    """
    Business logic layer that manages task operations (add, update, delete, mark complete).
    Interacts with the repository layer to persist data.
    """

    def __init__(self, repository: InMemoryTaskRepository = None):
        self.repository = repository or InMemoryTaskRepository()

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task with the given title and optional description.

        Args:
            title: The task title (required)
            description: The task description (optional)

        Returns:
            The created Task object with generated ID and timestamps
        """
        # Create a new task instance
        task = Task(
            title=title,
            description=description,
            completed=False,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )

        # Save the task to the repository
        saved_task = self.repository.save(task)
        return saved_task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            List of all tasks
        """
        return self.repository.find_all()

    def update_task(self, task_id: str, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task by ID.

        Args:
            task_id: The ID of the task to update
            title: New title (if provided)
            description: New description (if provided)

        Returns:
            Updated Task object if found, None otherwise
        """
        # Get the current task
        current_task = self.repository.find_by_id(task_id)
        if not current_task:
            return None

        # Prepare update data
        update_data = {}
        if title is not None:
            update_data['title'] = title
        if description is not None:
            update_data['description'] = description

        # Perform the update
        updated_task = self.repository.update(task_id, update_data)
        return updated_task

    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if task was deleted, False if not found
        """
        return self.repository.delete(task_id)

    def mark_complete_task(self, task_id: str) -> Optional[Task]:
        """
        Toggle the completion status of a task by ID.

        Args:
            task_id: The ID of the task to mark complete/incomplete

        Returns:
            Updated Task object if found, None otherwise
        """
        # Get the current task
        current_task = self.repository.find_by_id(task_id)
        if not current_task:
            return None

        # Prepare update data to toggle completion status
        update_data = {'completed': not current_task.completed}

        # Perform the update
        updated_task = self.repository.update(task_id, update_data)
        return updated_task

    def get_task_by_id(self, task_id: str) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task object if found, None otherwise
        """
        return self.repository.find_by_id(task_id)