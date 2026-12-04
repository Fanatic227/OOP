import calendar


class Date:
    """Calendar date with leap-year check, string parsing, and month day count."""

    def __init__(self, year: int, month: int, day: int) -> None:
        """Initialize a validated calendar date with year, month, and day."""
        if (
            isinstance(year, bool)
            or isinstance(month, bool)
            or isinstance(day, bool)
            or not all(isinstance(v, int) for v in (year, month, day))
        ):
            raise ValueError("Year, month, and day must be integers.")

        if month < 1 or month > 12:
            raise ValueError("Month must be between 1 and 12.")

        max_day = self._days_in_month(year, month)
        if day < 1 or day > max_day:
            raise ValueError(
                f"Day {day} is invalid for {year:04d}-{month:02d} (max {max_day})."
            )

        self.year: int = year
        self.month: int = month
        self.day: int = day

    @staticmethod
    def _days_in_month(year: int, month: int) -> int:
        """Return the number of days in a given year and month."""
        if month in (1, 3, 5, 7, 8, 10, 12):
            return 31
        if month in (4, 6, 9, 11):
            return 30
        return 29 if Date.is_leap(year) else 28

    @classmethod
    def from_string(cls, date_str: str) -> "Date":
        """Create a Date instance from a 'YYYY-MM-DD' string."""
        if not isinstance(date_str, str):
            raise ValueError("Date string must be a string.")

        parts = date_str.strip().split("-")
        if len(parts) != 3 or any(not p.isdigit() or len(p) != expected_len for p, expected_len in zip(parts, (4, 2, 2))):
            raise ValueError("Date string must follow the 'YYYY-MM-DD' format.")

        year, month, day = (int(p) for p in parts)
        return cls(year, month, day)

    @staticmethod
    def is_leap(year: int) -> bool:
        """Return True if the given year is a leap year."""
        if isinstance(year, bool) or not isinstance(year, int):
            raise ValueError("Year must be an integer.")
        return calendar.isleap(year)

    def days_in_month(self) -> int:
        """Return the number of days in this date's month and year."""
        return self._days_in_month(self.year, self.month)


def demo() -> None:
    """Demonstrate Date creation, parsing, leap-year check, and month lengths."""
    d1 = Date(2025, 4, 15)
    d2 = Date.from_string("2024-02-29")
    d3 = Date.from_string("2023-02-28")

    for d in (d1, d2, d3):
        print(
            f"{d.year:04d}-{d.month:02d}-{d.day:02d} | "
            f"leap={Date.is_leap(d.year)} | days={d.days_in_month()}"
        )


if __name__ == "__main__":
    demo()