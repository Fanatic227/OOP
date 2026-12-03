import math

class Point:
    """Точка на двовимірній площині з координатами (x, y)."""

    def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
        self.x = self._validate_coord(x, "x")
        self.y = self._validate_coord(y, "y")

    @staticmethod
    def _validate_coord(value: float, name: str) -> float:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"Координата {name} має бути числом.")
        if not math.isfinite(value):
            raise ValueError(f"Координата {name} має бути скінченним числом.")
        return float(value)

    def distance_to(self, other: "Point") -> float:
        """Повертає евклідову відстань до іншої точки Point."""
        if not isinstance(other, Point):
            raise TypeError("Аргумент other має бути екземпляром Point.")
        return math.hypot(self.x - other.x, self.y - other.y)

    def move(self, dx: float, dy: float) -> None:
        """Зсуває точку на (dx, dy) та повертає оновлену точку."""
        step_x = self._validate_coord(dx, "dx")
        step_y = self._validate_coord(dy, "dy")
        self.x += step_x
        self.y += step_y

    def is_origin(self) -> bool:
        """Перевіряє, чи знаходиться точка в початку координат (0, 0)."""
        return math.isclose(self.x, 0.0, abs_tol=1e-9) and math.isclose(
            self.y, 0.0, abs_tol=1e-9
        )
