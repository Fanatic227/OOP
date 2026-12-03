import math


class Rectangle:
    """Rectangle with given width and height."""

    def __init__(self, width: float, height: float) -> None:
        self.width = self._validate_side(width, "width")
        self.height = self._validate_side(height, "height")

    @staticmethod
    def _validate_side(value: float, name: str) -> float:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"Side {name} must be a number.")
        if not math.isfinite(value) or value <= 0:
            raise ValueError(f"Side {name} must be a positive finite number.")
        return float(value)

    def area(self) -> float:
        """Return the area of the rectangle."""
        return self.width * self.height

    def perimeter(self) -> float:
        """Return the perimeter of the rectangle."""
        return 2 * (self.width + self.height)

    def is_square(self) -> bool:
        """Return True if the rectangle is a square."""
        return math.isclose(self.width, self.height, rel_tol=1e-9, abs_tol=1e-9)