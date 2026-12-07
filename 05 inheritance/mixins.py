class ReprMixin:
    """Mixin generating __repr__ from instance attributes."""

    def __repr__(self) -> str:
        attrs = ", ".join(f"{key}={value!r}" for key, value in self.__dict__.items())
        return f"{type(self).__name__}({attrs})"


class EqMixin:
    """Mixin generating __eq__ based on attributes for same-type instances."""

    def __eq__(self, other: object) -> bool:
        if type(other) is not type(self):
            return NotImplemented
        return self.__dict__ == other.__dict__


class Point(ReprMixin, EqMixin):
    """2D point using ReprMixin and EqMixin."""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y


class Book(ReprMixin, EqMixin):
    """Book using ReprMixin and EqMixin."""

    def __init__(self, title: str, author: str) -> None:
        if not title or not author:
            raise ValueError("Title and author must be non-empty.")
        self.title = title
        self.author = author