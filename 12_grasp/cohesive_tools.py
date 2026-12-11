class Stats:
    """High Cohesion class computing descriptive statistics from numeric series.

    Focused solely on statistical calculations without text or date logic.
    """

    def mean(self, values: list[float]) -> float:
        """Return arithmetic mean of values or 0.0 for empty list."""
        if not values:
            return 0.0
        return sum(values) / len(values)

    def median(self, values: list[float]) -> float:
        """Return median of values or 0.0 for empty list."""
        if not values:
            return 0.0
        ordered = sorted(values)
        mid = len(ordered) // 2
        if len(ordered) % 2 == 1:
            return float(ordered[mid])
        return (ordered[mid - 1] + ordered[mid]) / 2.0


class TextTools:
    """High Cohesion class providing slug generation and word counting.

    Focused strictly on text transformations without statistics or calendar rules.
    """

    def slugify(self, text: str) -> str:
        """Convert text into a lowercase hyphen-separated slug."""
        words = text.strip().lower().split()
        cleaned = ["".join(ch for ch in w if ch.isalnum()) for w in words]
        return "-".join(w for w in cleaned if w)

    def word_count(self, text: str) -> int:
        """Return number of whitespace-separated words in text."""
        return len(text.strip().split()) if text.strip() else 0


class Calendar:
    """High Cohesion class handling leap years and month day counts.

    Focused exclusively on calendar rules without statistics or text processing.
    """

    def is_leap_year(self, year: int) -> bool:
        """Return True if Gregorian year is a leap year."""
        if year <= 0:
            raise ValueError("Year must be positive.")
        return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

    def days_in_month(self, year: int, month: int) -> int:
        """Return number of days in given year and month (1..12)."""
        if month < 1 or month > 12:
            raise ValueError("Month must be between 1 and 12.")
        if month == 2:
            return 29 if self.is_leap_year(year) else 28
        if month in {4, 6, 9, 11}:
            return 30
        return 31