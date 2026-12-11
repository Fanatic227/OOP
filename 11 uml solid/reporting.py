from abc import ABC, abstractmethod


class ReportData:
    """Holds numeric values and calculates sum and average statistics."""

    def __init__(self, title: str, values: list[float]) -> None:
        if not title or not title.strip():
            raise ValueError("Report title must be non-empty.")
        self.title = title.strip()
        self.values = [float(v) for v in values]

    def total(self) -> float:
        """Return sum of report values."""
        return sum(self.values)

    def average(self) -> float:
        """Return average of report values or 0.0 when empty."""
        if not self.values:
            return 0.0
        return self.total() / len(self.values)


class Formatter(ABC):
    """Abstract formatter for report data."""

    @abstractmethod
    def format(self, report: ReportData) -> str:
        """Format report data into string."""


class TextFormatter(Formatter):
    """Formats report data as human-readable text."""

    def format(self, report: ReportData) -> str:
        """Return text representation of report statistics."""
        return (
            f"Report: {report.title}\n"
            f"Sum: {report.total():.2f}\n"
            f"Avg: {report.average():.2f}"
        )


class CsvFormatter(Formatter):
    """Formats report data as CSV."""

    def format(self, report: ReportData) -> str:
        """Return CSV representation of report statistics."""
        return f"title,sum,avg\n{report.title},{report.total():.2f},{report.average():.2f}"


class Saver(ABC):
    """Abstract storage target for rendered reports."""

    @abstractmethod
    def save(self, name: str, content: str) -> None:
        """Persist report content under name."""


class MemorySaver(Saver):
    """In-memory saver implementation."""

    def __init__(self) -> None:
        self.saved: dict[str, str] = {}

    def save(self, name: str, content: str) -> None:
        """Store formatted content in dictionary."""
        self.saved[name] = content