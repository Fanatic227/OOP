from collections import defaultdict
from dataclasses import dataclass
from typing import Callable, TypeVar

T = TypeVar("T")
K = TypeVar("K")


@dataclass
class Employee:
    """Employee record with name, department, and salary."""

    name: str
    dept: str
    salary: float

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Employee name must be non-empty.")
        if not self.dept or not self.dept.strip():
            raise ValueError("Department must be non-empty.")
        if self.salary < 0:
            raise ValueError("Salary cannot be negative.")
        self.name = self.name.strip()
        self.dept = self.dept.strip()
        self.salary = float(self.salary)


def sort_employees(items: list[Employee]) -> list[Employee]:
    """Return new list sorted by department ascending and salary descending."""
    return sorted(items, key=lambda e: (e.dept, -e.salary))


def group_by(items: list[T], key: Callable[[T], K]) -> dict[K, list[T]]:
    """Group items into a dictionary by key function."""
    grouped: dict[K, list[T]] = defaultdict(list)
    for item in items:
        grouped[key(item)].append(item)
    return dict(grouped)


def top_n(items: list[Employee], n: int) -> list[Employee]:
    """Return top n highest-paid employees."""
    if n < 0:
        raise ValueError("n cannot be negative.")
    if n == 0:
        return []
    return sorted(items, key=lambda e: e.salary, reverse=True)[:n]


def dept_totals(items: list[Employee]) -> dict[str, float]:
    """Return total salary per department."""
    totals: dict[str, float] = defaultdict(float)
    for emp in items:
        totals[emp.dept] += emp.salary
    return dict(totals)