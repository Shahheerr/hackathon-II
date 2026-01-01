# Todo CLI Application

A Phase I In-Memory Python Console Todo App that allows users to manage their tasks through a clean menu-driven interface.

## Features

- Add tasks with title and optional description
- View all tasks with their completion status
- Update task details (title and description)
- Delete tasks
- Mark tasks as complete/incomplete with toggle functionality

## Requirements

- Python 3.12+
- UV package manager (optional, for dependency management)

## Installation

1. Clone the repository
2. Install the package:
   ```bash
   pip install -e .
   ```

   Or if using UV:
   ```bash
   uv sync
   uv run todo
   ```

## Usage

Run the application:

```bash
todo
```

Or directly with Python:

```bash
python -m src.cli.todo_cli
```

## Architecture

The application follows a Service-Oriented Architecture with clear separation of concerns:

- **Models**: Located in `src/models/` - Contains data models (e.g., Task)
- **Services**: Located in `src/services/` - Contains business logic (e.g., TaskService)
- **Repositories**: Located in `src/repositories/` - Contains data access layer (e.g., InMemoryTaskRepository)
- **Utils**: Located in `src/utils/` - Contains utility functions (e.g., validation)
- **CLI**: Located in `src/cli/` - Contains user interface logic (e.g., TodoCLI)

## File Structure

```
src/
├── models/
│   └── task.py                    # Task model with id, title, description, completed, timestamps
├── services/
│   └── task_service.py           # Business logic for task operations using repository pattern
├── repositories/
│   └── in_memory_task_repository.py  # In-memory storage with repository interface
├── utils/
│   └── validation.py             # Validation utilities for input checking
└── cli/
    └── todo_cli.py               # Menu-driven CLI interface for user interaction

tests/
├── unit/
│   ├── models/
│   ├── services/
│   ├── repositories/
│   └── utils/
└── integration/
    └── cli/
```

## Development

This project uses:
- Type hints for better code quality and IDE support
- Black for code formatting
- MyPy for type checking
- Flake8 for linting

### Running Tests

```bash
pytest
```

### Building

```bash
pip install -e .
```

## Technologies Used

- Python 3.12+
- Dataclasses for models
- Type hints for type safety
- In-memory storage (with repository pattern for future DB integration)
- Standard library only (no external dependencies)

## Future Enhancements

- Database integration (Phase II)
- Web API (Phase II)
- Authentication (Phase II)
- Advanced filtering and search (Phase III)