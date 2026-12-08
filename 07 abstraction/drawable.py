from typing import Protocol, runtime_checkable


@runtime_checkable
class Drawable(Protocol):
    """Structural protocol for objects that can draw themselves."""

    def draw(self) -> str:
        """Draw the object and return rendering text."""


class Circle:
    """Circle without explicit Drawable inheritance."""

    def __init__(self, radius: float) -> None:
        if radius <= 0:
            raise ValueError("Radius must be positive.")
        self.radius = radius

    def draw(self) -> str:
        """Draw circle."""
        return f"Circle(r={self.radius})"


class Label:
    """Text label without explicit Drawable inheritance."""

    def __init__(self, text: str) -> None:
        self.text = text

    def draw(self) -> str:
        """Draw label."""
        return f"Label({self.text!r})"


def render_all(items: list[object]) -> list[str]:
    """Render only items satisfying the Drawable protocol."""
    return [item.draw() for item in items if isinstance(item, Drawable)]