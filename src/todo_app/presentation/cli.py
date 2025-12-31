"""
This module defines the CLI, parses commands, and orchestrates the application.
This version implements a long-running, interactive menu-driven session.
"""
from todo_app.domain.task import Task
from todo_app.repository.in_memory_repository import InMemoryRepository
from todo_app.use_cases import task_management
from todo_app.presentation import view

def parse_command(input_str: str):
    """
    Parses a command string into a command and its arguments.
    A very simple parser for this specific application's needs.
    """
    parts = input_str.strip().split(maxsplit=1)
    command = parts[0].lower() if parts else None
    args_str = parts[1] if len(parts) > 1 else ""
    
    # Handle quoted descriptions for 'add' and 'update'
    if command in ('add', 'update'):
        if command == 'add':
            if args_str.startswith('"') and args_str.endswith('"'):
                return command, [args_str[1:-1]]
            return command, [args_str] # allow unquoted for simplicity
        
        if command == 'update':
            # e.g., update 1 "new description"
            id_part, desc_part = args_str.split(maxsplit=1)
            if desc_part.startswith('"') and desc_part.endswith('"'):
                description = desc_part[1:-1]
            else:
                description = desc_part
            return command, [id_part, description]

    return command, args_str.split()


def main(repo: InMemoryRepository):
    """
    The main function to run the interactive CLI session.

    Args:
        repo: An instance of the repository to be used by the application.
    """
    print("Welcome to the Todo CLI Application!")
    print("Available commands: add, view, update, delete, complete, exit")

    while True:
        try:
            input_str = input("> ")
            command, args = parse_command(input_str)

            if command == "exit":
                print("Goodbye!")
                break
            
            elif command == "add":
                if not args:
                    view.render_error("Error: Missing description for 'add' command.")
                    continue
                description = args[0]
                result = task_management.add_task(repo, description)
                if isinstance(result, Task):
                    view.render_success(f'Task "{result.description}" added with ID {result.id}.')
                else:
                    view.render_error(result)

            elif command == "view":
                tasks = task_management.view_tasks(repo)
                view.render_task_list(tasks)

            elif command == "update":
                if len(args) < 2:
                    view.render_error("Error: 'update' requires a task ID and a new description.")
                    continue
                try:
                    task_id = int(args[0])
                    description = args[1]
                    result = task_management.update_task(repo, task_id, description)
                    if isinstance(result, Task):
                        view.render_success(f"Task {task_id} updated.")
                    else:
                        view.render_error(result)
                except ValueError:
                    view.render_error("Error: Invalid ID format. Please provide a number.")

            elif command == "delete":
                if not args:
                    view.render_error("Error: Missing task ID for 'delete' command.")
                    continue
                try:
                    task_id = int(args[0])
                    result = task_management.delete_task(repo, task_id)
                    if result is True:
                        view.render_success(f"Task {task_id} deleted.")
                    else:
                        view.render_error(result)
                except ValueError:
                    view.render_error("Error: Invalid ID format. Please provide a number.")
            
            elif command == "complete":
                if not args:
                    view.render_error("Error: Missing task ID for 'complete' command.")
                    continue
                try:
                    task_id = int(args[0])
                    result = task_management.complete_task(repo, task_id)
                    if isinstance(result, Task):
                        view.render_success(f"Task {task_id} marked as complete.")
                    elif "already marked as complete" in str(result):
                        view.render_info(str(result))
                    else:
                        view.render_error(str(result))
                except ValueError:
                    view.render_error("Error: Invalid ID format. Please provide a number.")
            
            elif command:
                view.render_error(f"Unknown command: '{command}'")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            view.render_error(f"An unexpected error occurred: {e}")