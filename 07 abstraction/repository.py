from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Student:
    """Student entity."""

    id: int
    name: str

    def __post_init__(self) -> None:
        if self.id <= 0:
            raise ValueError("Student id must be positive.")
        if not self.name or not self.name.strip():
            raise ValueError("Student name must be non-empty.")


class Repository(ABC):
    """Abstract repository for entities."""

    @abstractmethod
    def add(self, entity: Student) -> None:
        """Add new entity."""

    @abstractmethod
    def get(self, entity_id: int) -> Student:
        """Return entity by id or raise KeyError."""

    @abstractmethod
    def all(self) -> list[Student]:
        """Return all stored entities."""

    @abstractmethod
    def remove(self, entity_id: int) -> None:
        """Remove entity by id or raise KeyError."""


class InMemoryRepository(Repository):
    """In-memory repository for Student entities."""

    def __init__(self) -> None:
        self._items: dict[int, Student] = {}

    def add(self, entity: Student) -> None:
        """Add student or raise ValueError on duplicate id."""
        if entity.id in self._items:
            raise ValueError(f"Duplicate student id: {entity.id}")
        self._items[entity.id] = entity

    def get(self, entity_id: int) -> Student:
        """Get student by id or raise KeyError."""
        if entity_id not in self._items:
            raise KeyError(f"Student not found: {entity_id}")
        return self._items[entity_id]

    def all(self) -> list[Student]:
        """Return list of all students."""
        return list(self._items.values())

    def remove(self, entity_id: int) -> None:
        """Remove student by id or raise KeyError."""
        if entity_id not in self._items:
            raise KeyError(f"Student not found: {entity_id}")
        del self._items[entity_id]