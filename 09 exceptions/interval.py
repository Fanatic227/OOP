class IntervalError(Exception):
    """Base exception for interval errors."""


class InvariantError(IntervalError):
    """Raised when an operation would violate interval invariant lo <= hi."""

    def __init__(self, lo: float, hi: float, message: str = "Invariant lo <= hi violated.") -> None:
        self.lo = lo
        self.hi = hi
        self.message = message
        super().__init__(f"{message} (lo={lo}, hi={hi})")


class Interval:
    """Closed interval [lo, hi] preserving invariant lo <= hi."""

    def __init__(self, lo: float, hi: float) -> None:
        if lo > hi:
            raise InvariantError(lo, hi, "Initial lower bound exceeds upper bound.")
        self._lo = float(lo)
        self._hi = float(hi)

    @property
    def lo(self) -> float:
        """Return lower bound."""
        return self._lo

    @property
    def hi(self) -> float:
        """Return upper bound."""
        return self._hi

    def shift(self, d: float) -> None:
        """Shift both bounds by delta d while preserving lo <= hi."""
        new_lo = self._lo + float(d)
        new_hi = self._hi + float(d)
        if new_lo > new_hi:
            raise InvariantError(new_lo, new_hi, "Shift broke invariant.")
        self._lo = new_lo
        self._hi = new_hi

    def widen(self, k: float) -> None:
        """Expand lower bound down by k and upper bound up by k."""
        if k < 0:
            raise InvariantError(self._lo, self._hi, "Widen step k cannot be negative.")
        new_lo = self._lo - float(k)
        new_hi = self._hi + float(k)
        if new_lo > new_hi:
            raise InvariantError(new_lo, new_hi, "Widen broke invariant.")
        self._lo = new_lo
        self._hi = new_hi

    def set_lo(self, x: float) -> None:
        """Set lower bound to x if x <= hi; otherwise raise InvariantError without mutating."""
        new_lo = float(x)
        if new_lo > self._hi:
            raise InvariantError(new_lo, self._hi, "New lower bound exceeds upper bound.")
        self._lo = new_lo