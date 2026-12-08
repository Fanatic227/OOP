class Employee:
    """Employee participating in zero or more Teams (many-to-many aggregation)."""

    def __init__(self, name: str, salary: float) -> None:
        if not name or not name.strip():
            raise ValueError("Employee name must be non-empty.")
        if salary < 0:
            raise ValueError("Salary cannot be negative.")
        self.name = name.strip()
        self.salary = float(salary)
        self._teams: list["Team"] = []

    @property
    def teams(self) -> tuple[str, ...]:
        """Return team names this employee belongs to."""
        return tuple(team.name for team in self._teams)

    def _attach_team(self, team: "Team") -> None:
        if team not in self._teams:
            self._teams.append(team)

    def _detach_team(self, team: "Team") -> None:
        if team in self._teams:
            self._teams.remove(team)


class Team:
    """Team aggregating Employee objects with two-way membership sync (aggregation)."""

    def __init__(self, name: str) -> None:
        if not name or not name.strip():
            raise ValueError("Team name must be non-empty.")
        self.name = name.strip()
        self._members: list[Employee] = []

    @property
    def members(self) -> tuple[Employee, ...]:
        """Return read-only tuple of team members."""
        return tuple(self._members)

    def add_member(self, employee: Employee) -> None:
        """Add employee to team and link team on employee."""
        if not isinstance(employee, Employee):
            raise TypeError("Expected an Employee instance.")
        if employee not in self._members:
            self._members.append(employee)
            employee._attach_team(self)

    def remove_member(self, employee: Employee) -> None:
        """Remove employee from team and unlink team on employee."""
        if employee in self._members:
            self._members.remove(employee)
            employee._detach_team(self)

    def total_salary(self) -> float:
        """Return total salary of all team members."""
        return sum(member.salary for member in self._members)