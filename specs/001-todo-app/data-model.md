# Data Model: Phase I Todo CLI Application

## Entities

### Task

**Description**: Represents a single todo item with all required attributes for the application.

**Attributes**:
- `id` (str): Unique identifier for the task, generated using UUID
- `title` (str): Required title of the task
- `description` (Optional[str]): Optional description of the task
- `completed` (bool): Boolean flag indicating completion status, default False
- `created_at` (datetime): Timestamp when the task was created
- `updated_at` (datetime): Timestamp when the task was last updated

**Validation Rules**:
- `id` must be a valid UUID string format
- `title` must not be empty or None
- `title` length must be between 1 and 200 characters
- `description` length must be less than 1000 characters if provided
- `completed` must be a boolean value
- `created_at` and `updated_at` must be valid datetime objects

**State Transitions**:
- Task starts as `completed=False` when created
- Task can transition to `completed=True` when marked complete
- Task can transition back to `completed=False` when marked incomplete
- `updated_at` is updated whenever any field changes

### TaskRepository Interface

**Description**: Abstract interface defining the contract for task storage operations.

**Methods**:
- `save(task: Task) -> Task`: Save a task and return the saved task
- `find_by_id(task_id: str) -> Optional[Task]`: Find a task by its ID, return None if not found
- `find_all() -> List[Task]`: Find all tasks
- `update(task_id: str, task_data: dict) -> Optional[Task]`: Update a task by ID, return updated task or None if not found
- `delete(task_id: str) -> bool`: Delete a task by ID, return True if successful

### InMemoryTaskRepository (Implementation)

**Description**: In-memory implementation of the TaskRepository interface using Python list storage.

**Implementation Details**:
- Uses a Python list to store Task objects in memory
- Thread-safe operations using appropriate locking mechanisms
- Maintains data consistency during concurrent operations
- Provides O(1) lookup for find_by_id using an additional dictionary index

## Relationships

- Task entity is independent, no relationships with other entities
- Repository pattern allows for future database implementations
- Service layer interacts with repository through the interface

## Constraints

- Task IDs must be unique within the system
- No duplicate tasks allowed
- All timestamps are stored in UTC timezone
- Data is persisted only in memory (lost when application stops)