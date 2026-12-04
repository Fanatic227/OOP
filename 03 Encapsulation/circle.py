import math


class Circle:
    """Circle with validated radius property and cached area computation."""

    def __init__(self, radius: float) -> None:
        """Initialize a Circle with a positive radius and invalid/empty cache."""
        self._radius: float = 1.0
        self._cached_area: float | None = None
        self._compute_count: int = 0
        self.radius = radius

    @property
    def radius(self) -> float:
        """Return the circle's radius."""
        return self._radius

    @radius.setter
    def radius(self, value: float) -> None:
        """Set a positive radius and invalidate the cached area."""
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Radius must be a positive number.")
        self._radius = float(value)
        self._cached_area = None

    @property
    def compute_count(self) -> int:
        """Return how many times the area has actually been computed."""
        return self._compute_count

    @property
    def area(self) -> float:
        """Return the circle's area, computing it only when cache is invalidated."""
        if self._cached_area is None:
            self._cached_area = math.pi * (self._radius ** 2)
            self._compute_count += 1
        return self._cached_area