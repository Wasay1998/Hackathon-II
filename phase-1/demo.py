import argparse
import sys
import os

# Adjust path to find core and todo
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from core.service import TodoService
from todo import run_cli

def main():
    print("--- Phase-1 Todo CLI Demo (Unified Memory) ---")
    service = TodoService()

    # Define a helper to simulate CLI args
    def exec_todo(command_args):
        print(f"Running: todo {' '.join(command_args)}")
        # Construct a simple namespace object to mimic argparse output
        class Args:
            def __init__(self, cmd, desc=None, tid=None):
                self.command = cmd
                self.description = desc
                self.id = tid

        cmd = command_args[0]
        desc = command_args[1] if cmd == "add" else None
        tid = int(command_args[1]) if cmd in ["complete", "delete"] else None

        run_cli(service, Args(cmd, desc, tid))
        print()

    # 1. List empty
    exec_todo(["list"])

    # 2. Add tasks
    exec_todo(["add", "Buy milk"])
    exec_todo(["add", "Finish hackathon"])
    exec_todo(["add", "Sleep"])

    # 3. List tasks
    exec_todo(["list"])

    # 4. Complete a task
    exec_todo(["complete", "1"])

    # 5. List tasks again
    exec_todo(["list"])

    # 6. Delete a task
    exec_todo(["delete", "3"])

    # 7. Final list
    exec_todo(["list"])
    print("--- Demo Complete ---")

if __name__ == "__main__":
    main()
