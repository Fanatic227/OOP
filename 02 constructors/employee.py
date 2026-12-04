class Employee:
    """Employee with a default salary and a class-level instance counter."""

    count: int = 0

    def __init__(self, name: str, salary: float = 10000) -> None:
        """Initialize an employee and increment the total employee count."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Employee name must be a non-empty string.")
        if not isinstance(salary, (int, float)) or isinstance(salary, bool) or salary < 0:
            raise ValueError("Salary must be a non-negative number.")

        self.name: str = name.strip()
        self.salary: float = float(salary)
        Employee.count += 1

    def raise_salary(self, percent: float) -> float:
        """Increase salary by a given percentage and return the updated salary."""
        if not isinstance(percent, (int, float)) or isinstance(percent, bool) or percent < 0:
            raise ValueError("Raise percentage must be a non-negative number.")

        self.salary += self.salary * (percent / 100)
        return self.salary


def demo() -> None:
    """Demonstrate Employee usage across multiple instances."""
    Employee.count = 0
    emp1 = Employee("Olena")
    emp2 = Employee("Marko", 15000)
    emp3 = Employee("Iryna", 0)

    emp1.raise_salary(10)
    emp2.raise_salary(0)

    print(f"Total employees: {Employee.count}")
    print(f"{emp1.name}: {emp1.salary}")
    print(f"{emp2.name}: {emp2.salary}")
    print(f"{emp3.name}: {emp3.salary}")


if __name__ == "__main__":
    demo()