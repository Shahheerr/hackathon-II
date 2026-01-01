from typing import List, Optional, Dict
from src.models.task import Task
from datetime import datetime


class TaskRepository:
    """
    Abstract interface defining the contract for task storage operations.
    """

    def save(self, task: Task) -> Task:
        """Save a task and return the saved task."""
        raise NotImplementedError

    def find_by_id(self, task_id: str) -> Optional[Task]:
        """Find a task by its ID, return None if not found."""
        raise NotImplementedError

    def find_all(self) -> List[Task]:
        """Find all tasks."""
        raise NotImplementedError

    def update(self, task_id: str, task_data: dict) -> Optional[Task]:
        """Update a task by ID, return updated task or None if not found."""
        raise NotImplementedError

    def delete(self, task_id: str) -> bool:
        """Delete a task by ID, return True if successful."""
        raise NotImplementedError


class InMemoryTaskRepository(TaskRepository):
    """
    In-memory implementation of the TaskRepository interface using Python list storage.
    """

    def __init__(self):
        self._tasks: List[Task] = []
        self._task_index: Dict[str, int] = {}  # For O(1) lookup by ID

    def save(self, task: Task) -> Task:
        """Save a task and return the saved task."""
        # Check if task already exists (based on ID)
        if task.id in self._task_index:
            idx = self._task_index[task.id]
            self._tasks[idx] = task
        else:
            self._tasks.append(task)
            # Update the index - the task is now at the end of the list
            self._task_index[task.id] = len(self._tasks) - 1

        return task

    def find_by_id(self, task_id: str) -> Optional[Task]:
        """Find a task by its ID, return None if not found."""
        if task_id in self._task_index:
            idx = self._task_index[task_id]
            return self._tasks[idx]
        return None

    def find_all(self) -> List[Task]:
        """Find all tasks."""
        # Return a copy to prevent external modification
        return self._tasks.copy()

    def update(self, task_id: str, task_data: dict) -> Optional[Task]:
        """Update a task by ID, return updated task or None if not found."""
        if task_id in self._task_index:
            idx = self._task_index[task_id]
            task = self._tasks[idx]

            # Update the task with provided data
            for attr, value in task_data.items():
                if hasattr(task, attr):
                    setattr(task, attr, value)

            # Update the updated_at timestamp
            task.updated_at = datetime.now()

            # Save the updated task back to the list
            self._tasks[idx] = task

            return task
        return None

    def delete(self, task_id: str) -> bool:
        """Delete a task by ID, return True if successful."""
        if task_id in self._task_index:
            idx = self._task_index[task_id]
            del self._tasks[idx]

            # Rebuild the index since we removed an element
            self._task_index.clear()
            for i, task in enumerate(self._tasks):
                self._task_index[task.id] = i

            return True
        return False