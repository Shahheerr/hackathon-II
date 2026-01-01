# Quickstart Guide: Phase I Todo CLI Application

## Prerequisites

- Python 3.12 or higher
- pip (Python package installer)
- Git (for version control)

## Installation

### Option 1: Direct Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. Install the package in development mode:
   ```bash
   pip install -e .
   ```

### Option 2: Using UV (Recommended)

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

## Running the Application

### Method 1: Direct Python Execution
```bash
python -m src.cli.todo_cli
```

### Method 2: Using the Entry Point
```bash
todo
```

### Method 3: After Installation
```bash
pip install -e .
todo
```

## Basic Usage

1. **Adding a Task**:
   - Select option 1 from the menu
   - Enter a task title when prompted
   - Optionally add a description
   - The task will be created with a unique ID and timestamp

2. **Viewing Tasks**:
   - Select option 2 from the menu
   - All tasks will be displayed with their status ([X] for completed, [ ] for pending)

3. **Updating a Task**:
   - Select option 3 from the menu
   - Enter the task ID you want to update
   - Provide new title or description as needed

4. **Deleting a Task**:
   - Select option 4 from the menu
   - Enter the task ID you want to delete

5. **Marking Task Complete**:
   - Select option 5 from the menu
   - Enter the task ID to toggle its completion status

6. **Exiting**:
   - Select option 6 from the menu or use Ctrl+C

## Development Setup

1. **Initialize the Project**:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. **Install Dependencies**:
   ```bash
   pip install -e .
   # Or if using UV:
   uv sync
   ```

3. **Run Tests**:
   ```bash
   pytest
   ```

4. **Code Quality Checks**:
   ```bash
   # Linting
   flake8 src/

   # Type checking
   mypy src/

   # Formatting
   black src/
   ```

## Troubleshooting

### Common Issues

1. **Module Import Error**:
   - Ensure you're running from the project root
   - Verify the package is installed with `pip install -e .`

2. **Unicode Display Issues**:
   - The application uses ASCII-compatible indicators [X] and [ ] for task status
   - On some Windows systems, ensure console encoding is properly configured

3. **Permission Errors**:
   - Make sure you have write permissions in the project directory
   - If installing system-wide, you may need administrator privileges

### Configuration

The application uses the following configuration by default:
- Data stored in-memory (not persistent across sessions)
- UTF-8 encoding for console output
- Standard input/output for user interaction
- No external dependencies beyond Python standard library

## Testing

Run all unit tests:
```bash
pytest tests/unit/
```

Run integration tests:
```bash
pytest tests/integration/
```

Run all tests with coverage:
```bash
pytest --cov=src tests/
```

## Architecture Overview

The application follows a service-oriented architecture:
- **Models**: Data structures (Task)
- **Repositories**: Data access layer (InMemoryTaskRepository)
- **Services**: Business logic (TaskService)
- **Utilities**: Helper functions (Validation)
- **CLI**: User interface layer (TodoCLI)

This architecture ensures separation of concerns and allows for easy extension in future phases.