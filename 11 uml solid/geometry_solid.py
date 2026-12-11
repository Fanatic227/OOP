from abc import ABC, abstractmethod


class Shape(ABC):
    """Immutable geometric shape abstraction."""

    @abstractmethod
    def area(self) -> float:
        """Return shape area."""


class Rectangle(Shape):
    """Immutable rectangle with independent width and height."""

    def __init__(self, width: float, height: float) -> None:
        if width < 0 or height < 0:
            raise ValueError("Dimensions cannot be negative.")
        self._width = float(width)
        self._height = float(height)

    @property
    def width(self) -> float:
        """Return rectangle width."""
        return self._width

    @property
    def height(self) -> float:
        """Return rectangle height."""
        return self._height

    def area(self) -> float:
        """Return width * height."""
        return self._width * self._height

    def with_size(self, width: float, height: float) -> "Rectangle":
        """Return new Rectangle with specified width and height."""
        return Rectangle(width, height)


class Circle(Shape):
    """Immutable circle shape."""

    def __init__(self, radius: float) -> None:
        if radius < 0:
            raise ValueError("Radius cannot be negative.")
        self._radius = float(radius)

    @property
    def radius(self) -> float:
        """Return circle radius."""
        return self._radius

    def area(self) -> float:
        """Return circle area."""
        return 3.141592653589793 * (self._radius ** 2)


def stretch(rect: Rectangle) -> Rectangle:
    """Return a 5x4 Rectangle (area 20) without mutating original."""
    return rect.with_size(5.0, 4.0)