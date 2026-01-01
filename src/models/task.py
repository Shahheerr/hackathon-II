from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
import uuid


def _generate_id():
    return str(uuid.uuid4())


def _current_time():
    return datetime.now()


@dataclass
class Task:
    """
    Represents a single todo item with id, title, description, completed status, and timestamps.
    """
    id: str = field(default_factory=_generate_id)
    title: str = field(default="")
    description: Optional[str] = field(default=None)
    completed: bool = field(default=False)
    created_at: datetime = field(default_factory=_current_time)
    updated_at: datetime = field(default_factory=_current_time)

    def __post_init__(self):
        """Validate required fields."""
        if not self.title:
            raise ValueError("Title is required for a task")