import json
import os
from typing import List
from .models import TodoTask, TodoStatus

class TodoService:
    def __init__(self, storage_file="todo_tasks.json"):
        self.storage_file = storage_file
        self.tasks: List[TodoTask] = []
        self._next_id = 1
        self.load_tasks()

    def load_tasks(self):
        """Load tasks from the storage file if it exists."""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r') as f:
                    data = json.load(f)
                    self.tasks = [TodoTask.from_dict(task) for task in data.get('tasks', [])]
                    self._next_id = data.get('next_id', 1)
            except (json.JSONDecodeError, KeyError):
                # If there's an error loading, start with empty tasks
                self.tasks = []
                self._next_id = 1
        else:
            # If no storage file exists, start with empty tasks
            self.tasks = []
            self._next_id = 1

    def save_tasks(self):
        """Save tasks to the storage file."""
        data = {
            'tasks': [task.to_dict() for task in self.tasks],
            'next_id': self._next_id
        }
        with open(self.storage_file, 'w') as f:
            json.dump(data, f)

    def add_task(self, description: str) -> TodoTask:
        if not description.strip():
            raise ValueError("Task description cannot be empty")

        task = TodoTask(id=self._next_id, description=description)
        self.tasks.append(task)
        self._next_id += 1
        self.save_tasks()  # Save after adding
        return task

    def get_all_tasks(self) -> List[TodoTask]:
        return self.tasks

    def complete_task(self, task_id: int) -> bool:
        for task in self.tasks:
            if task.id == task_id:
                task.status = TodoStatus.COMPLETED
                self.save_tasks()  # Save after updating
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks.pop(i)
                self.save_tasks()  # Save after deleting
                return True
        return False
