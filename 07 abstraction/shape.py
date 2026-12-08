from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """Abstract base class for shapes."""

    @abstractmethod
    def area(self) -> float:
        """Return shape area."""

    @abstractmethod
    def perimeter(self) -> float:
        """Return shape perimeter."""

    def describe(self) -> str:
        """Return human-readable summary of area and perimeter."""
        return f"{type(self).__name__}: area={self.area():.2f}, perimeter={self.perimeter():.2f}"


class Rect(Shape):
    """Rectangle shape."""

    def __init__(self, width: float, height: float) -> None:
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive.")
        self.width = float(width)
        self.height = float(height)

    def area(self) -> float:
        """Return rectangle area."""
        return self.width * self.height

    def perimeter(self) -> float:
        """Return rectangle perimeter."""
        return 2 * (self.width + self.height)


class Circle(Shape):
    """Circle shape."""

    def __init__(self, radius: float) -> None:
        if radius <= 0:
            raise ValueError("Radius must be positive.")
        self.radius = float(radius)

    def area(self) -> float:
        """Return circle area."""
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        """Return circle circumference."""
        return 2 * math.pi * self.radius