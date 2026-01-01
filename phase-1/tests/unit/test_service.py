import pytest
from core.service import TodoService
from core.models import TodoStatus

def test_add_task():
    service = TodoService()
    task = service.add_task("Buy milk")
    assert task.description == "Buy milk"
    assert task.id == 1
    assert task.status == TodoStatus.PENDING
    assert len(service.tasks) == 1

def test_add_empty_task():
    service = TodoService()
    with pytest.raises(ValueError, match="Task description cannot be empty"):
        service.add_task("")
    with pytest.raises(ValueError, match="Task description cannot be empty"):
        service.add_task("   ")

def test_get_all_tasks():
    service = TodoService()
    service.add_task("Task 1")
    service.add_task("Task 2")
    tasks = service.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].description == "Task 1"
    assert tasks[1].description == "Task 2"

def test_complete_task():
    service = TodoService()
    task = service.add_task("Task to complete")
    success = service.complete_task(task.id)
    assert success is True
    assert task.status == TodoStatus.COMPLETED

def test_complete_nonexistent_task():
    service = TodoService()
    success = service.complete_task(999)
    assert success is False

def test_delete_task():
    service = TodoService()
    task = service.add_task("Task to delete")
    success = service.delete_task(task.id)
    assert success is True
    assert len(service.tasks) == 0

def test_delete_nonexistent_task():
    service = TodoService()
    success = service.delete_task(999)
    assert success is False
