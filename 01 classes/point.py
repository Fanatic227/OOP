import math


class Point:
    """Point on a 2D plane with coordinates (x, y)."""

    def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
        self.x = self._validate_coord(x, "x")
        self.y = self._validate_coord(y, "y")

    @staticmethod
    def _validate_coord(value: float, name: str) -> float:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"Coordinate {name} must be a number.")
        if not math.isfinite(value):
            raise ValueError(f"Coordinate {name} must be a finite number.")
        return float(value)

    def distance_to(self, other: "Point") -> float:
        """Return the Euclidean distance to another Point."""
        if not isinstance(other, Point):
            raise TypeError("Argument other must be a Point instance.")
        return math.hypot(self.x - other.x, self.y - other.y)

    def move(self, dx: float, dy: float) -> None:
        """Move the point by (dx, dy)."""
        step_x = self._validate_coord(dx, "dx")
        step_y = self._validate_coord(dy, "dy")
        self.x += step_x
        self.y += step_y

    def is_origin(self) -> bool:
        """Check whether the point is at the origin (0, 0)."""
        return math.isclose(self.x, 0.0, abs_tol=1e-9) and math.isclose(
            self.y, 0.0, abs_tol=1e-9
        )
