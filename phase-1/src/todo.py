import argparse
import sys
from core.service import TodoService

def run_cli(service, args):
    if args.command == "add":
        try:
            task = service.add_task(args.description)
            print(f"Added task {task.id}: {task.description}")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.command == "list":
        tasks = service.get_all_tasks()
        if not tasks:
            print("Your todo list is currently empty.")
        else:
            print(f"{'ID':<4} {'Status':<10} {'Description'}")
            print("-" * 30)
            for t in tasks:
                print(f"{t.id:<4} {t.status.value:<10} {t.description}")
    elif args.command == "complete":
        if service.complete_task(args.id):
            print(f"Task {args.id} marked as completed.")
        else:
            print(f"Error: Task {args.id} not found", file=sys.stderr)
            sys.exit(1)
    elif args.command == "delete":
        if service.delete_task(args.id):
            print(f"Task {args.id} deleted.")
        else:
            print(f"Error: Task {args.id} not found", file=sys.stderr)
            sys.exit(1)
    else:
        parser = argparse.ArgumentParser(description="Todo CLI Core")
        # Note: This is a bit redundant but handles the case where no command is passed
        print("Error: No command specified", file=sys.stderr)

def main():
    parser = argparse.ArgumentParser(description="Todo CLI Core")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", type=str, help="Task description")

    # List command
    subparsers.add_parser("list", help="List all tasks")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as completed")
    complete_parser.add_argument("id", type=int, help="Task ID")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID")

    args = parser.parse_args()
    service = TodoService()  # Use default storage file
    run_cli(service, args)

if __name__ == "__main__":
    main()
