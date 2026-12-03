from typing import Optional
import math


class Student:
    """Student with a name and a list of grades."""

    def __init__(self, name: str, grades: Optional[list[float]] = None) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Student name cannot be empty.")
        self.name = name.strip()
        self._grades: list[float] = []
        if grades is not None:
            for g in grades:
                self.add_grade(g)

    @staticmethod
    def _validate_grade(grade: float) -> float:
        if isinstance(grade, bool) or not isinstance(grade, (int, float)):
            raise TypeError("Grade must be a number.")
        if not math.isfinite(grade) or not (0 <= grade <= 100):
            raise ValueError("Grade must be between 0 and 100.")
        return float(grade)

    def add_grade(self, g: float) -> None:
        """Add a grade to the student's list."""
        self._grades.append(self._validate_grade(g))

    def average(self) -> float:
        """Return average grade (0.0 if there are no grades)."""
        if not self._grades:
            return 0.0
        return sum(self._grades) / len(self._grades)

    def best(self) -> Optional[float]:
        """Return the highest grade or None if there are no grades."""
        if not self._grades:
            return None
        return max(self._grades)

    def has_debt(self) -> bool:
        """Return True if any grade is below 60."""
        return any(g < 60 for g in self._grades)
