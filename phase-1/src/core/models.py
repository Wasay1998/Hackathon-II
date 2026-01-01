from dataclasses import dataclass
from enum import Enum
import json

class TodoStatus(Enum):
    PENDING = "Pending"
    COMPLETED = "Completed"

@dataclass
class TodoTask:
    id: int
    description: str
    status: TodoStatus = TodoStatus.PENDING

    def to_dict(self):
        """Convert the task to a dictionary for JSON serialization."""
        return {
            'id': self.id,
            'description': self.description,
            'status': self.status.value
        }

    @classmethod
    def from_dict(cls, data):
        """Create a TodoTask from a dictionary."""
        status = TodoStatus(data['status']) if isinstance(data['status'], str) else data['status']
        return cls(
            id=data['id'],
            description=data['description'],
            status=status
        )
