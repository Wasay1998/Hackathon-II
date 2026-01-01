import subprocess
import pytest

def run_todo(args):
    result = subprocess.run(
        ["python", "src/todo.py"] + args,
        capture_output=True,
        text=True
    )
    return result

def test_cli_add_list_flow():
    # Add a task
    res = run_todo(["add", "Test Task"])
    assert res.returncode == 0
    assert "Added task 1: Test Task" in res.stdout

    # List tasks
    res = run_todo(["list"])
    assert res.returncode == 0
    assert "1" in res.stdout
    assert "Pending" in res.stdout
    assert "Test Task" in res.stdout

def test_cli_empty_list():
    res = run_todo(["list"])
    assert "Your todo list is currently empty." in res.stdout

def test_cli_invalid_command():
    res = run_todo(["invalid"])
    assert res.returncode != 0
