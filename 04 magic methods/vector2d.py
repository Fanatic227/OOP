import math


class Vector:
    """2D vector with arithmetic, norm, equality, and dot product."""

    def __init__(self, x: float, y: float) -> None:
        """Initialize a 2D vector with numeric coordinates."""
        if isinstance(x, bool) or isinstance(y, bool) or not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
            raise ValueError("Coordinates must be numbers.")
        self._x, self._y = float(x), float(y)

    def __str__(self) -> str:
        """Return string representation."""
        return f"({self._x}, {self._y})"

    def __repr__(self) -> str:
        """Return constructor representation."""
        return f"Vector({self._x!r}, {self._y!r})"

    def __add__(self, other: object) -> "Vector":
        """Return new vector sum."""
        return Vector(self._x + other._x, self._y + other._y) if isinstance(other, Vector) else NotImplemented

    def __sub__(self, other: object) -> "Vector":
        """Return new vector difference."""
        return Vector(self._x - other._x, self._y - other._y) if isinstance(other, Vector) else NotImplemented

    def __mul__(self, scalar: object) -> "Vector":
        """Scale vector by number on the right."""
        if isinstance(scalar, bool) or not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector(self._x * float(scalar), self._y * float(scalar))

    def __rmul__(self, scalar: object) -> "Vector":
        """Scale vector by number on the left."""
        return self.__mul__(scalar)

    def __neg__(self) -> "Vector":
        """Return negated vector."""
        return Vector(-self._x, -self._y)

    def __abs__(self) -> float:
        """Return Euclidean length."""
        return math.hypot(self._x, self._y)

    def __eq__(self, other: object) -> bool:
        """Check component-wise equality."""
        return (self._x == other._x and self._y == other._y) if isinstance(other, Vector) else NotImplemented

    def dot(self, other: "Vector") -> float:
        """Return dot product with another Vector."""
        if not isinstance(other, Vector):
            raise ValueError("Expected another Vector.")
        return self._x * other._x + self._y * other._y