from dataclasses import dataclass
from enum import Enum, IntEnum


class Status(Enum):
    """Task workflow status."""

    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class Priority(IntEnum):
    """Task priority ordered by numeric severity."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


@dataclass
class Task:
    """Task item with title, priority, and workflow status."""

    title: str
    priority: Priority = Priority.MEDIUM
    status: Status = Status.TODO

    def __post_init__(self) -> None:
        if not self.title or not self.title.strip():
            raise ValueError("Task title must be non-empty.")
        self.title = self.title.strip()

    def advance(self) -> Status:
        """Advance task status to next stage; raise ValueError if already DONE."""
        if self.status == Status.TODO:
            self.status = Status.DOING
        elif self.status == Status.DOING:
            self.status = Status.DONE
        else:
            raise ValueError("Task is already DONE.")
        return self.status


def by_status(tasks: list[Task], status: Status) -> list[Task]:
    """Return tasks matching given status."""
    return [t for t in tasks if t.status == status]


def next_task(tasks: list[Task]) -> Task | None:
    """Return unfinished task with highest priority, or None if none exist."""
    unfinished = [t for t in tasks if t.status != Status.DONE]
    if not unfinished:
        return None
    return max(unfinished, key=lambda t: int(t.priority))   