class Enrollment:
    """Represents a student's enrollment in a course."""

    def __init__(self, student: str, course_title: str) -> None:
        """Create Enrollment record for a student and course title."""
        if not student or not student.strip():
            raise ValueError("Student name must be non-empty.")
        self.student = student.strip()
        self.course_title = course_title


class Course:
    """Creator for Enrollment instances because Course aggregates and tracks enrollments.

    Course contains, records, and manages Enrollment objects within its capacity.
    """

    def __init__(self, title: str, capacity: int) -> None:
        """Initialize Course with non-empty title and non-negative capacity."""
        if not title or not title.strip():
            raise ValueError("Course title must be non-empty.")
        if capacity < 0:
            raise ValueError("Capacity cannot be negative.")
        self.title = title.strip()
        self._capacity = int(capacity)
        self._enrollments: list[Enrollment] = []

    def enroll(self, student: str) -> Enrollment:
        """Create and store an Enrollment; raise ValueError on duplicate or overflow."""
        clean_name = student.strip() if isinstance(student, str) else ""
        if not clean_name:
            raise ValueError("Student name must be non-empty.")
        if any(e.student == clean_name for e in self._enrollments):
            raise ValueError(f"Student {clean_name!r} is already enrolled.")
        if len(self._enrollments) >= self._capacity:
            raise ValueError("Course capacity reached.")
        enrollment = Enrollment(clean_name, self.title)
        self._enrollments.append(enrollment)
        return enrollment

    def students(self) -> tuple[str, ...]:
        """Return tuple of enrolled student names."""
        return tuple(e.student for e in self._enrollments)