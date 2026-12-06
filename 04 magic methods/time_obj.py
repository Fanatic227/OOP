class Time:
    """Normalized time supporting addition, subtraction, comparisons, and hashing."""

    DAY_SEC = 86400

    def __init__(self, hours: int = 0, minutes: int = 0, seconds: int = 0) -> None:
        """Initialize and normalize non-negative hours, minutes, and seconds."""
        for val in (hours, minutes, seconds):
            if isinstance(val, bool) or not isinstance(val, int) or val < 0:
                raise ValueError("Time components must be non-negative integers.")
        self._total = (hours * 3600 + minutes * 60 + seconds) % self.DAY_SEC

    @classmethod
    def _from_sec(cls, sec: int) -> "Time":
        """Create Time from normalized seconds."""
        return cls(0, 0, sec % cls.DAY_SEC)

    @property
    def parts(self) -> tuple[int, int, int]:
        """Return (hours, minutes, seconds)."""
        h, rem = divmod(self._total, 3600)
        m, s = divmod(rem, 60)
        return h, m, s

    def __str__(self) -> str:
        """Format as HH:MM:SS."""
        h, m, s = self.parts
        return f"{h:02d}:{m:02d}:{s:02d}"

    def __repr__(self) -> str:
        """Return constructor representation."""
        h, m, s = self.parts
        return f"Time({h!r}, {m!r}, {s!r})"

    def __add__(self, other: object) -> "Time":
        """Return new normalized Time sum."""
        return Time._from_sec(self._total + other._total) if isinstance(other, Time) else NotImplemented

    def __sub__(self, other: object) -> "Time":
        """Return new Time difference; reject negative result."""
        if not isinstance(other, Time):
            return NotImplemented
        diff = self._total - other._total
        if diff < 0:
            raise ValueError("Time cannot go below 00:00:00.")
        return Time._from_sec(diff)

    def __eq__(self, other: object) -> bool:
        """Check equality."""
        return self._total == other._total if isinstance(other, Time) else NotImplemented

    def __lt__(self, other: object) -> bool:
        """Check if self < other."""
        return self._total < other._total if isinstance(other, Time) else NotImplemented

    def __le__(self, other: object) -> bool:
        """Check if self <= other."""
        return self._total <= other._total if isinstance(other, Time) else NotImplemented

    def __gt__(self, other: object) -> bool:
        """Check if self > other."""
        return self._total > other._total if isinstance(other, Time) else NotImplemented

    def __ge__(self, other: object) -> bool:
        """Check if self >= other."""
        return self._total >= other._total if isinstance(other, Time) else NotImplemented

    def __hash__(self) -> int:
        """Return hash value."""
        return hash(self._total)