class Shape:
    """Base geometric shape."""

    def __init__(self, name: str = "shape") -> None:
        self.name = name

    def area(self) -> float:
        """Return shape area."""
        return 0.0


class Rectangle(Shape):
    """Rectangle with width and height."""

    def __init__(self, width: float, height: float) -> None:
        super().__init__("rectangle")
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive.")
        self.width = float(width)
        self.height = float(height)

    def area(self) -> float:
        return self.width * self.height


class Square(Rectangle):
    """Square implemented as a safe Rectangle with equal sides."""

    def __init__(self, side: float) -> None:
        if side <= 0:
            raise ValueError("Side must be positive.")
        super().__init__(side, side)
        self.name = "square"

    @property
    def side(self) -> float:
        """Return square side length."""
        return self.width

    def area(self) -> float:
        return super().area()