from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Employee:
    """Employee record with role and base salary."""

    emp_id: int
    name: str
    role: str
    base_salary: float


class SalaryStrategy(ABC):
    """Abstract strategy for salary calculation."""

    @abstractmethod
    def compute(self, employee: Employee) -> float:
        """Compute salary for employee."""


class StandardSalary(SalaryStrategy):
    """Default salary calculation without bonus."""

    def compute(self, employee: Employee) -> float:
        """Return base salary."""
        return employee.base_salary


class DeveloperSalary(SalaryStrategy):
    """Salary calculation with 20% bonus."""

    def compute(self, employee: Employee) -> float:
        """Return base salary plus 20% bonus."""
        return round(employee.base_salary * 1.20, 2)


class ManagerSalary(SalaryStrategy):
    """Salary calculation with 30% bonus."""

    def compute(self, employee: Employee) -> float:
        """Return base salary plus 30% bonus."""
        return round(employee.base_salary * 1.30, 2)


class EmployeeRepository:
    """Repository storing employee records."""

    def __init__(self) -> None:
        self._employees: dict[int, Employee] = {}

    def save(self, employee: Employee) -> None:
        """Save employee record."""
        self._employees[employee.emp_id] = employee

    def get(self, emp_id: int) -> Employee:
        """Return employee by id."""
        return self._employees[emp_id]


class PayslipFormatter:
    """Formats employee payslip output."""

    def format(self, employee: Employee, salary: float) -> str:
        """Return formatted payslip text."""
        return f"{employee.name} [{employee.role}]: {salary:.2f}"


class Payroll:
    """Coordinates salary computation, saving, and payslip formatting."""

    def __init__(
        self,
        repo: EmployeeRepository,
        formatter: PayslipFormatter,
        strategies: dict[str, SalaryStrategy] | None = None,
    ) -> None:
        self.repo = repo
        self.formatter = formatter
        self.strategies = dict(strategies) if strategies else {}
        self._fallback = StandardSalary()

    def register(self, role: str, strategy: SalaryStrategy) -> None:
        """Register strategy for role without modifying existing code."""
        self.strategies[role] = strategy

    def run(self, employee: Employee) -> str:
        """Save employee, calculate salary, and format payslip."""
        self.repo.save(employee)
        strategy = self.strategies.get(employee.role, self._fallback)
        total_salary = strategy.compute(employee)
        return self.formatter.format(employee, total_salary)    