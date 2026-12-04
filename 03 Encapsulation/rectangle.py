class Rectangle:
    """Rectangle with positive width and height properties and computed area/perimeter."""

    def __init__(self, width: float, height: float) -> None:
        """Initialize a Rectangle with positive width and height."""
        self._width: float = 1.0
        self._height: float = 1.0
        self.width = width
        self.height = height

    @staticmethod
    def _validate_positive_side(value: float, side_name: str) -> float:
        """Validate that a side dimension is a strictly positive number."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{side_name} must be a number.")
        numeric = float(value)
        if numeric <= 0:
            raise ValueError(f"{side_name} must be greater than 0.")
        return numeric

    @property
    def width(self) -> float:
        """Return the rectangle's width."""
        return self._width

    @width.setter
    def width(self, value: float) -> None:
        """Set the rectangle's width (must be > 0)."""
        self._width = self._validate_positive_side(value, "Width")

    @property
    def height(self) -> float:
        """Return the rectangle's height."""
        return self._height

    @height.setter
    def height(self, value: float) -> None:
        """Set the rectangle's height (must be > 0)."""
        self._height = self._validate_positive_side(value, "Height")

    @property
    def area(self) -> float:
        """Return the computed area of the rectangle."""
        return self._width * self._height

    @property
    def perimeter(self) -> float:
        """Return the computed perimeter of the rectangle."""
        return 2.0 * (self._width + self._height)