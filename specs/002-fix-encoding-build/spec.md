# Feature Specification: Fix Encoding and Build Configuration

**Feature Branch**: `002-fix-encoding-build`
**Created**: 2026-01-01
**Status**: Draft
**Input**: User description: "Objective: Address all critical and medium issues identified in the Test Review to ensure Windows compatibility, correct build configuration, and automated testing readiness.

Requirements & Tasks:

Git Workflow:

Create a new branch named fix-encoding-and-build-config.

Fix Encoding Issues (CRITICAL):

In src/cli/todo_cli.py, replace Unicode characters ✓ and ○ with ASCII-compatible status indicators: [X] for completed and [ ] for pending.

Add import sys and sys.stdout.reconfigure(encoding='utf-8') at the entry point to improve console output resilience.

Fix Build Configuration (CRITICAL):

Update pyproject.toml. Change build-backend from "setuptools" to "setuptools.build_meta".

Update [tool.setuptools.packages.find] to correctly discover the src package.

Package Initialization (MEDIUM):

Create empty __init__.py files in the following directories to turn them into valid Python packages:

src/

src/models/

src/services/

src/cli/

src/utils/

Automated Testing Setup (MEDIUM):

Implement basic unit tests in tests/unit/services/test_task_service.py to cover:

Adding a task.

Getting all tasks.

Deleting a task.

Ensure pytest is configured as the test runner in pyproject.toml.

Acceptance Criteria:

The view_tasks command must work on Windows without UnicodeEncodeError.

pip install -e . (editable install) must work without build-backend errors.

Running pytest should successfully find and execute the new unit tests.

All changes must strictly follow the project Constitution."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Windows Compatibility (Priority: P1)

As a Windows user, I want the todo application to display properly without Unicode encoding errors so that I can view my tasks correctly.

**Why this priority**: This is critical for cross-platform compatibility. Without this fix, Windows users will encounter errors when viewing tasks.

**Independent Test**: Can be fully tested by running the application on Windows and verifying that task status indicators display correctly without UnicodeEncodeError.

**Acceptance Scenarios**:

1. **Given** I am on a Windows system with the todo app installed, **When** I run the view_tasks command, **Then** the task status indicators display as ASCII characters [X] and [ ] without any Unicode errors
2. **Given** I am on a system with restricted encoding, **When** I run the application, **Then** the console output is properly configured to handle UTF-8 characters

---

### User Story 2 - Build Configuration Fix (Priority: P1)

As a developer, I want the build configuration to work properly so that I can install the package using pip install -e . without errors.

**Why this priority**: This is critical for development and distribution. Without proper build configuration, the package cannot be properly installed or distributed.

**Independent Test**: Can be fully tested by running pip install -e . and verifying it completes without build-backend errors.

**Acceptance Scenarios**:

1. **Given** I have the project source code, **When** I run pip install -e ., **Then** the package installs successfully without build-backend errors
2. **Given** the package is configured correctly, **When** I run python -m src.cli.todo_cli, **Then** the application runs properly with all modules accessible

---

### User Story 3 - Package Structure Initialization (Priority: P2)

As a Python developer, I want proper package initialization so that the modules are recognized as valid Python packages.

**Why this priority**: This ensures proper Python package structure and enables proper module discovery and imports.

**Independent Test**: Can be fully tested by verifying that all modules can be imported correctly as Python packages.

**Acceptance Scenarios**:

1. **Given** __init__.py files exist in all required directories, **When** I try to import modules from src/, **Then** all modules import successfully without import errors

---

### User Story 4 - Automated Testing Setup (Priority: P2)

As a developer, I want basic unit tests to be available so that I can verify the core functionality works properly.

**Why this priority**: This ensures quality and provides a safety net for future changes to the TaskService functionality.

**Independent Test**: Can be fully tested by running pytest and verifying it finds and executes the new unit tests successfully.

**Acceptance Scenarios**:

1. **Given** unit tests exist for TaskService, **When** I run pytest, **Then** the tests execute successfully and verify core functionality
2. **Given** pytest is configured properly, **When** I run pytest, **Then** it discovers and runs the tests in tests/unit/services/

---

### Edge Cases

- What happens when the system encoding cannot be reconfigured?
- How does the system handle systems with different default encodings?
- What happens when the package is installed in different environments (virtual env, system-wide, etc.)?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST replace Unicode characters ✓ and ○ with ASCII-compatible indicators [X] and [ ] in the CLI output
- **FR-002**: System MUST configure sys.stdout encoding to UTF-8 at the entry point to improve console output resilience
- **FR-003**: System MUST update pyproject.toml build-backend to "setuptools.build_meta" for proper build configuration
- **FR-004**: System MUST update [tool.setuptools.packages.find] configuration to correctly discover the src package
- **FR-005**: System MUST create __init__.py files in src/, src/models/, src/services/, src/cli/, and src/utils/ directories
- **FR-006**: System MUST implement unit tests in tests/unit/services/test_task_service.py that cover adding, getting, and deleting tasks
- **FR-007**: System MUST configure pytest as the test runner in pyproject.toml
- **FR-008**: System MUST ensure the view_tasks command works on Windows without UnicodeEncodeError
- **FR-009**: System MUST ensure pip install -e . works without build-backend errors
- **FR-010**: System MUST ensure pytest successfully finds and executes the new unit tests

### Key Entities *(include if feature involves data)*

- **TaskService**: Core service that manages task operations (add, get, delete, update, mark complete)
- **CLI Interface**: User interface that displays tasks and handles user input
- **Package Configuration**: Build system configuration for proper installation and distribution

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Windows users can run the view_tasks command without encountering UnicodeEncodeError
- **SC-002**: pip install -e . completes successfully without build-backend errors (100% success rate)
- **SC-003**: pytest discovers and executes all unit tests in tests/unit/services/ with 100% pass rate
- **SC-004**: All required __init__.py files are created and Python modules are properly recognized as packages
- **SC-005**: ASCII status indicators [X] and [ ] are displayed correctly instead of Unicode characters ✓ and ○
