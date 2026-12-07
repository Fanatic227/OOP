from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """Abstract base class for geometric shapes."""

    @abstractmethod
    def area(self) -> float:
        """Return shape area."""

    @abstractmethod
    def perimeter(self) -> float:
        """Return shape perimeter."""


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


class Rectangle(Shape):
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


class Triangle(Shape):
    """Triangle shape defined by three sides."""

    def __init__(self, a: float, b: float, c: float) -> None:
        if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Invalid triangle side lengths.")
        self.a, self.b, self.c = float(a), float(b), float(c)

    def area(self) -> float:
        """Return triangle area via Heron's formula."""
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self) -> float:
        """Return triangle perimeter."""
        return self.a + self.b + self.c


def total_area(shapes: list[Shape]) -> float:
    """Return total area of given shapes."""
    return sum(shape.area() for shape in shapes)


def largest(shapes: list[Shape]) -> Shape | None:
    """Return shape with largest area, or None if list is empty."""
    if not shapes:
        return None
    return max(shapes, key=lambda shape: shape.area())


def sort_by_area(shapes: list[Shape], reverse: bool = False) -> list[Shape]:
    """Return new list of shapes sorted by area."""
    return sorted(shapes, key=lambda shape: shape.area(), reverse=reverse)