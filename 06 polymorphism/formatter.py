from abc import ABC, abstractmethod


class TextFormatter(ABC):
    """Abstract text formatter."""

    @abstractmethod
    def format(self, s: str) -> str:
        """Format input string."""


class UpperFormatter(TextFormatter):
    """Convert text to uppercase."""

    def format(self, s: str) -> str:
        """Return uppercase string."""
        return s.upper()


class ReverseFormatter(TextFormatter):
    """Reverse text characters."""

    def format(self, s: str) -> str:
        """Return reversed string."""
        return s[::-1]


class TrimFormatter(TextFormatter):
    """Strip leading and trailing whitespace."""

    def format(self, s: str) -> str:
        """Return trimmed string."""
        return s.strip()


class CensorFormatter(TextFormatter):
    """Replace forbidden words with asterisks."""

    def __init__(self, words: list[str]) -> None:
        self.words = [w for w in words if w]

    def format(self, s: str) -> str:
        """Return censored string."""
        result = s
        for word in self.words:
            result = result.replace(word, "*" * len(word))
        return result


class Pipeline:
    """Apply a sequence of text formatters."""

    def __init__(self, formatters: list[TextFormatter] | None = None) -> None:
        self.formatters = list(formatters) if formatters else []

    def run(self, text: str) -> str:
        """Run all formatters sequentially on text."""
        current = text
        for fmt in self.formatters:
            current = fmt.format(current)
        return current