class Employee:
    """Base employee class."""

    def __init__(self, name: str, base_rate: float) -> None:
        if not name or not name.strip():
            raise ValueError("Employee name must be non-empty.")
        if base_rate < 0:
            raise ValueError("Base rate cannot be negative.")
        self.name = name.strip()
        self.base_rate = base_rate

    def pay(self) -> float:
        """Calculate employee compensation."""
        return float(self.base_rate)


class Manager(Employee):
    """Employee with a fixed bonus."""

    def __init__(self, name: str, base_rate: float, bonus: float) -> None:
        super().__init__(name, base_rate)
        if bonus < 0:
            raise ValueError("Bonus cannot be negative.")
        self.bonus = bonus

    def pay(self) -> float:
        return super().pay() + self.bonus


class Developer(Employee):
    """Employee with a level-based allowance."""

    LEVEL_ALLOWANCE = {1: 0.0, 2: 500.0, 3: 1200.0, 4: 2000.0}

    def __init__(self, name: str, base_rate: float, level: int = 1) -> None:
        super().__init__(name, base_rate)
        if level not in self.LEVEL_ALLOWANCE:
            raise ValueError("Unsupported developer level.")
        self.level = level

    def pay(self) -> float:
        return super().pay() + self.LEVEL_ALLOWANCE[self.level]


def total_payroll(employees: list[Employee]) -> float:
    """Return total pay across all employees."""
    return sum(emp.pay() for emp in employees)