"""
Todo Console Application - Main Entry Point

This is the main application file that runs the console interface for the todo app.
"""

from todo_manager import TodoManager
import sys


def display_menu():
    """Display the main menu with available commands."""
    print("\n=== Todo Console Application ===")
    print("Available commands:")
    print("  add \"task description\"    - Add a new task")
    print("  list / view             - View all tasks")
    print("  update <id> \"desc\"      - Update task description")
    print("  delete <id>             - Delete a task")
    print("  complete <id>           - Mark task as complete")
    print("  incomplete <id>         - Mark task as incomplete")
    print("  help                    - Show this menu")
    print("  quit / exit             - Exit the application")
    print()


def parse_command(user_input):
    """Parse user command and extract command and arguments."""
    parts = user_input.strip().split()
    if not parts:
        return None, []

    command = parts[0].lower()
    args = parts[1:]

    # Handle quoted arguments
    if len(parts) > 1:
        # Join all parts and then split by quotes to handle quoted strings
        full_input = user_input.strip()
        args = []
        in_quotes = False
        current_arg = ""

        i = 0
        while i < len(full_input):
            char = full_input[i]

            if char == '"':
                in_quotes = not in_quotes
                i += 1
            elif char == ' ' and not in_quotes:
                if current_arg:
                    args.append(current_arg)
                    current_arg = ""
                i += 1
            else:
                current_arg += char
                i += 1

        if current_arg:
            args.append(current_arg)

        command = args.pop(0).lower() if args else command

    return command, args


def main():
    """Main application loop."""
    print("Welcome to the Todo Console Application!")
    print("Type 'help' for available commands.")

    todo_manager = TodoManager()

    while True:
        try:
            user_input = input("\n> ").strip()

            if not user_input:
                continue

            command, args = parse_command(user_input)

            if command in ['quit', 'exit']:
                print("Goodbye!")
                break
            elif command == 'help':
                display_menu()
            elif command == 'add':
                if len(args) >= 1:
                    try:
                        description = " ".join(args)
                        todo_manager.add_task(description)
                        print(f"Task added successfully!")
                    except ValueError as e:
                        print(f"Error: {str(e)}")
                else:
                    print("Usage: add \"task description\"")
            elif command in ['list', 'view']:
                tasks = todo_manager.view_tasks()
                if not tasks:
                    print("No tasks in your list.")
                else:
                    for task_str in tasks:
                        print(task_str)
            elif command == 'update':
                if len(args) >= 2:
                    try:
                        task_id = int(args[0])
                        new_description = args[1]
                        if todo_manager.update_task(task_id, new_description):
                            print(f"Task {task_id} updated successfully!")
                        else:
                            print(f"Task with ID {task_id} not found.")
                    except ValueError as e:
                        if "invalid literal" in str(e):
                            print("Invalid task ID. Please provide a number.")
                        else:
                            print(f"Error: {str(e)}")
                else:
                    print("Usage: update <id> \"new description\"")
            elif command in ['complete', 'done']:
                if len(args) == 1:
                    try:
                        task_id = int(args[0])
                        if todo_manager.mark_task_complete(task_id):
                            print(f"Task {task_id} marked as complete!")
                        else:
                            print(f"Task with ID {task_id} not found.")
                    except ValueError:
                        print("Invalid task ID. Please provide a number.")
                else:
                    print("Usage: complete <id>")
            elif command == 'incomplete':
                if len(args) == 1:
                    try:
                        task_id = int(args[0])
                        if todo_manager.mark_task_incomplete(task_id):
                            print(f"Task {task_id} marked as incomplete!")
                        else:
                            print(f"Task with ID {task_id} not found.")
                    except ValueError:
                        print("Invalid task ID. Please provide a number.")
                else:
                    print("Usage: incomplete <id>")
            elif command == 'delete':
                if len(args) == 1:
                    try:
                        task_id = int(args[0])
                        if todo_manager.delete_task(task_id):
                            print(f"Task {task_id} deleted successfully!")
                        else:
                            print(f"Task with ID {task_id} not found.")
                    except ValueError:
                        print("Invalid task ID. Please provide a number.")
                else:
                    print("Usage: delete <id>")
            else:
                print(f"Unknown command: {command}. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except EOFError:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")


if __name__ == "__main__":
    main()