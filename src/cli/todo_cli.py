import logging
from typing import Optional
from src.services.task_service import TaskService
from src.models.task import Task
from src.utils.validation import validate_task_title, validate_task_id


class TodoCLI:
    """
    Menu-driven CLI interface that provides access to task operations.
    """

    def __init__(self):
        self.task_service = TaskService()
        # Set up logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('todo_app.log'),
                logging.StreamHandler()  # Also log to console
            ]
        )
        self.logger = logging.getLogger(__name__)

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("         TODO APPLICATION")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Exit")
        print("="*40)

    def get_user_choice(self) -> str:
        """Get user's menu choice."""
        choice = input("Enter your choice (1-6): ").strip()
        return choice

    def add_task(self):
        """Add a new task with user input."""
        self.logger.info("Starting to add new task")
        print("\n--- Add New Task ---")
        try:
            title = input("Enter task title: ").strip()

            # Validate title
            is_valid, error_msg = validate_task_title(title)
            if not is_valid:
                self.logger.warning(f"Invalid title provided: {error_msg}")
                print(f"Error: {error_msg}")
                return

            description_input = input("Enter task description (optional, press Enter to skip): ").strip()
            description = description_input if description_input else None

            task = self.task_service.add_task(title, description)
            self.logger.info(f"Task added successfully with ID: {task.id}")
            print(f"Task added successfully! ID: {task.id}")
        except Exception as e:
            self.logger.error(f"Error adding task: {str(e)}")
            print(f"Error adding task: {str(e)}")

    def view_tasks(self):
        """Display all tasks."""
        self.logger.info("Starting to view all tasks")
        print("\n--- All Tasks ---")
        try:
            tasks = self.task_service.get_all_tasks()
            self.logger.info(f"Retrieved {len(tasks)} tasks")

            if not tasks:
                self.logger.info("No tasks found to display")
                print("No tasks found!")
                return

            for task in tasks:
                status = "[X]" if task.completed else "[ ]"
                print(f"{status} ID: {task.id}")
                print(f"    Title: {task.title}")
                if task.description:
                    print(f"    Description: {task.description}")
                print(f"    Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
                print(f"    Updated: {task.updated_at.strftime('%Y-%m-%d %H:%M:%S')}")
                print("-" * 40)
        except Exception as e:
            self.logger.error(f"Error viewing tasks: {str(e)}")
            print(f"Error viewing tasks: {str(e)}")

    def update_task(self):
        """Update an existing task."""
        self.logger.info("Starting to update task")
        print("\n--- Update Task ---")
        try:
            task_id = input("Enter task ID to update: ").strip()

            # Validate task ID
            is_valid, error_msg = validate_task_id(task_id)
            if not is_valid:
                self.logger.warning(f"Invalid task ID provided: {task_id} - {error_msg}")
                print(f"Error: {error_msg}")
                return

            self.logger.info(f"Attempting to update task with ID: {task_id}")

            task = self.task_service.get_task_by_id(task_id)
            if not task:
                self.logger.warning(f"Task with ID {task_id} not found for update")
                print(f"Task with ID {task_id} not found!")
                return

            print(f"Current title: {task.title}")
            new_title = input("Enter new title (press Enter to keep current): ").strip()
            new_title = new_title if new_title else None

            # Validate new title if provided
            if new_title is not None:
                is_valid, error_msg = validate_task_title(new_title)
                if not is_valid:
                    self.logger.warning(f"Invalid new title provided: {error_msg}")
                    print(f"Error: {error_msg}")
                    return

            print(f"Current description: {task.description or 'None'}")
            new_description = input("Enter new description (press Enter to keep current): ").strip()
            new_description = new_description if new_description else None

            updated_task = self.task_service.update_task(task_id, new_title, new_description)
            if updated_task:
                self.logger.info(f"Task updated successfully with ID: {task_id}")
                print("Task updated successfully!")
            else:
                self.logger.error(f"Failed to update task with ID: {task_id}")
                print("Failed to update task!")
        except Exception as e:
            self.logger.error(f"Error updating task: {str(e)}")
            print(f"Error updating task: {str(e)}")

    def delete_task(self):
        """Delete a task."""
        self.logger.info("Starting to delete task")
        print("\n--- Delete Task ---")
        try:
            task_id = input("Enter task ID to delete: ").strip()

            # Validate task ID
            is_valid, error_msg = validate_task_id(task_id)
            if not is_valid:
                self.logger.warning(f"Invalid task ID provided: {task_id} - {error_msg}")
                print(f"Error: {error_msg}")
                return

            self.logger.info(f"Attempting to delete task with ID: {task_id}")

            deleted = self.task_service.delete_task(task_id)
            if deleted:
                self.logger.info(f"Task deleted successfully with ID: {task_id}")
                print("Task deleted successfully!")
            else:
                self.logger.warning(f"Task with ID {task_id} not found for deletion")
                print(f"Task with ID {task_id} not found!")
        except Exception as e:
            self.logger.error(f"Error deleting task: {str(e)}")
            print(f"Error deleting task: {str(e)}")

    def mark_task_complete(self):
        """Toggle task completion status."""
        self.logger.info("Starting to mark task complete")
        print("\n--- Mark Task Complete ---")
        try:
            task_id = input("Enter task ID to toggle completion: ").strip()

            # Validate task ID
            is_valid, error_msg = validate_task_id(task_id)
            if not is_valid:
                self.logger.warning(f"Invalid task ID provided: {task_id} - {error_msg}")
                print(f"Error: {error_msg}")
                return

            self.logger.info(f"Attempting to toggle completion for task with ID: {task_id}")

            task = self.task_service.mark_complete_task(task_id)
            if task:
                status = "completed" if task.completed else "pending"
                self.logger.info(f"Task completion status toggled successfully for ID: {task_id}, now {status}")
                print(f"Task marked as {status}!")
            else:
                self.logger.warning(f"Task with ID {task_id} not found for completion toggle")
                print(f"Task with ID {task_id} not found!")
        except Exception as e:
            self.logger.error(f"Error marking task complete: {str(e)}")
            print(f"Error marking task complete: {str(e)}")

    def run(self):
        """Run the main CLI loop."""
        print("Welcome to the Todo Application!")

        while True:
            try:
                self.display_menu()
                choice = self.get_user_choice()

                if choice == '1':
                    self.add_task()
                elif choice == '2':
                    self.view_tasks()
                elif choice == '3':
                    self.update_task()
                elif choice == '4':
                    self.delete_task()
                elif choice == '5':
                    self.mark_task_complete()
                elif choice == '6':
                    print("Thank you for using the Todo Application!")
                    break
                else:
                    print("Invalid choice! Please enter a number between 1-6.")
            except KeyboardInterrupt:
                print("\n\nApplication interrupted by user. Goodbye!")
                break
            except Exception as e:
                print(f"An unexpected error occurred: {str(e)}")
                print("Please try again or contact support if the issue persists.")


def main():
    """Main entry point for the CLI application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()