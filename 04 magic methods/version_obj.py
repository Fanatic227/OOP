import re


class Version:
    """Numeric version (e.g. '1.2.10') supporting comparisons, equality, hash, and sorting."""

    _RE = re.compile(r"^\d+(?:\.\d+)*$")

    def __init__(self, version: str) -> None:
        """Initialize version from dot-separated non-negative integers."""
        if not isinstance(version, str) or not self._RE.match(version.strip()):
            raise ValueError("Version must look like '1.2.10'.")
        parts = [int(p) for p in version.strip().split(".")]
        while len(parts) > 1 and parts[-1] == 0:
            parts.pop()
        self._parts: tuple[int, ...] = tuple(parts)
        self._text: str = version.strip()

    def _pad(self, other: "Version") -> tuple[tuple[int, ...], tuple[int, ...]]:
        """Pad tuples with zeros to equal length."""
        n = max(len(self._parts), len(other._parts))
        return self._parts + (0,) * (n - len(self._parts)), other._parts + (0,) * (n - len(other._parts))

    def __eq__(self, other: object) -> bool:
        """Check version equality."""
        if not isinstance(other, Version):
            return NotImplemented
        a, b = self._pad(other)
        return a == b

    def __lt__(self, other: object) -> bool:
        """Check if self < other numerically."""
        if not isinstance(other, Version):
            return NotImplemented
        a, b = self._pad(other)
        return a < b

    def __le__(self, other: object) -> bool:
        """Check if self <= other numerically."""
        if not isinstance(other, Version):
            return NotImplemented
        a, b = self._pad(other)
        return a <= b

    def __gt__(self, other: object) -> bool:
        """Check if self > other numerically."""
        if not isinstance(other, Version):
            return NotImplemented
        a, b = self._pad(other)
        return a > b

    def __ge__(self, other: object) -> bool:
        """Check if self >= other numerically."""
        if not isinstance(other, Version):
            return NotImplemented
        a, b = self._pad(other)
        return a >= b

    def __hash__(self) -> int:
        """Return hash based on normalized version tuple."""
        return hash(self._parts)

    def __str__(self) -> str:
        """Return version string."""
        return self._text

    def __repr__(self) -> str:
        """Return constructor representation."""
        return f"Version({self._text!r})"