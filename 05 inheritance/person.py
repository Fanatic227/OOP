class Person:
    """Base person class."""

    def __init__(self, surname: str, age: int) -> None:
        if not surname or not surname.strip():
            raise ValueError("Surname must be non-empty.")
        if age < 0:
            raise ValueError("Age cannot be negative.")
        self.surname = surname.strip()
        self.age = age

    def info(self) -> str:
        """Return basic person details."""
        return f"{self.surname}, age {self.age}"


class Student(Person):
    """Student with a study group."""

    def __init__(self, surname: str, age: int, group: str) -> None:
        super().__init__(surname, age)
        if not group or not group.strip():
            raise ValueError("Group must be non-empty.")
        self.group = group.strip()

    def info(self) -> str:
        return f"{super().info()}, group {self.group}"


class Teacher(Person):
    """Teacher with a department."""

    def __init__(self, surname: str, age: int, department: str) -> None:
        super().__init__(surname, age)
        if not department or not department.strip():
            raise ValueError("Department must be non-empty.")
        self.department = department.strip()

    def info(self) -> str:
        return f"{super().info()}, dept {self.department}"


def get_students(people: list[Person]) -> list[Student]:
    """Return all Student instances from a list of Person objects."""
    return [person for person in people if isinstance(person, Student)]