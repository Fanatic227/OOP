class Student:
    """Student with immutable read-only id, validated name, and tuple grades."""

    def __init__(self, student_id: int | str, name: str) -> None:
        """Initialize a Student with immutable id, validated name, and empty grades."""
        if isinstance(student_id, bool) or not isinstance(student_id, (int, str)):
            raise ValueError("Student id must be an int or non-empty str.")
        if isinstance(student_id, str) and not student_id.strip():
            raise ValueError("Student id string cannot be empty.")

        self._id: int | str = student_id.strip() if isinstance(student_id, str) else student_id
        self._name: str = ""
        self.name = name
        self._grades: list[float] = []

    @property
    def id(self) -> int | str:
        """Return the immutable student identifier (read-only)."""
        return self._id

    @property
    def name(self) -> str:
        """Return the student's name."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """Set the student's name after validating non-empty string."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Student name must be a non-empty string.")
        self._name = value.strip()

    @property
    def grades(self) -> tuple[float, ...]:
        """Return student grades as an immutable tuple."""
        return tuple(self._grades)

    def add_grade(self, grade: float) -> tuple[float, ...]:
        """Validate and append a grade in [0, 100], returning updated grades tuple."""
        if isinstance(grade, bool) or not isinstance(grade, (int, float)):
            raise ValueError("Grade must be a number.")
        numeric = float(grade)
        if numeric < 0.0 or numeric > 100.0:
            raise ValueError("Grade must be between 0 and 100.")
        self._grades.append(numeric)
        return self.grades