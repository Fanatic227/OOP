from abc import ABC, abstractmethod
from typing import Callable


class Shape(ABC):
    """Abstract product for Factory pattern."""

    @abstractmethod
    def area(self) -> float:
        """Compute area of shape."""


class Circle(Shape):
    """Circle shape created via factory."""

    def __init__(self, radius: float) -> None:
        """Initialize Circle with non-negative radius."""
        if radius < 0:
            raise ValueError("Radius cannot be negative.")
        self.radius = float(radius)

    def area(self) -> float:
        """Return circle area."""
        return round(3.141592653589793 * (self.radius ** 2), 4)


class Rect(Shape):
    """Rectangle shape created via factory."""

    def __init__(self, width: float, height: float) -> None:
        """Initialize Rect with non-negative width and height."""
        if width < 0 or height < 0:
            raise ValueError("Dimensions cannot be negative.")
        self.width = float(width)
        self.height = float(height)

    def area(self) -> float:
        """Return rectangle area."""
        return round(self.width * self.height, 4)


class Square(Rect):
    """Square shape with equal sides."""

    def __init__(self, side: float) -> None:
        """Initialize Square with non-negative side length."""
        super().__init__(side, side)


class ShapeFactory:
    """Factory pattern: registry-based creator supporting extension without edits."""

    def __init__(self) -> None:
        """Register built-in shapes: circle, rect, square."""
        self._creators: dict[str, Callable[..., Shape]] = {}
        self.register("circle", Circle)
        self.register("rect", Rect)
        self.register("square", Square)

    def register(self, kind: str, creator: Callable[..., Shape]) -> None:
        """Register or replace creator callable for shape kind."""
        clean = kind.strip().lower()
        if not clean:
            raise ValueError("Shape kind must be non-empty.")
        self._creators[clean] = creator

    def create(self, kind: str, *args: object) -> Shape:
        """Instantiate shape by kind or raise ValueError for unknown kind."""
        clean = kind.strip().lower() if isinstance(kind, str) else ""
        if clean not in self._creators:
            raise ValueError(f"Unknown shape kind: {kind!r}")
        return self._creators[clean](*args)