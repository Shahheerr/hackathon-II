"""
Validation utilities for the Todo application.
"""

from typing import Optional
import re
import uuid


def validate_task_title(title: str) -> tuple[bool, str]:
    """
    Validate a task title.

    Args:
        title: The task title to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not title or not title.strip():
        return False, "Title is required"

    if len(title.strip()) > 200:
        return False, "Title must be 200 characters or less"

    return True, ""


def validate_task_description(description: Optional[str]) -> tuple[bool, str]:
    """
    Validate a task description.

    Args:
        description: The task description to validate (can be None)

    Returns:
        Tuple of (is_valid, error_message)
    """
    if description is None:
        return True, ""

    if len(description) > 1000:
        return False, "Description must be 1000 characters or less"

    return True, ""


def validate_task_id(task_id: str) -> tuple[bool, str]:
    """
    Validate a task ID.

    Args:
        task_id: The task ID to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not task_id or not task_id.strip():
        return False, "Task ID is required"

    try:
        uuid.UUID(task_id)
        return True, ""
    except ValueError:
        return False, "Invalid task ID format - must be a valid UUID"


def validate_title_length(title: str, min_length: int = 1, max_length: int = 200) -> tuple[bool, str]:
    """
    Validate the length of a title.

    Args:
        title: The title to validate
        min_length: Minimum allowed length
        max_length: Maximum allowed length

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not isinstance(title, str):
        return False, "Title must be a string"

    stripped_title = title.strip()

    if len(stripped_title) < min_length:
        return False, f"Title must be at least {min_length} character(s)"

    if len(stripped_title) > max_length:
        return False, f"Title must be no more than {max_length} characters"

    return True, ""


def is_empty_string(value: str) -> bool:
    """
    Check if a string is empty or contains only whitespace.

    Args:
        value: The string to check

    Returns:
        True if the string is empty or contains only whitespace, False otherwise
    """
    return not value or not value.strip()