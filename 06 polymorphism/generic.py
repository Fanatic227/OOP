from typing import Callable, Generic, TypeVar

T = TypeVar("T")


def largest(items: list[T], key: Callable[[T], object] | None = None) -> T:
    """Return largest item using optional key function."""
    if not items:
        raise ValueError("Items list must not be empty.")
    if key is None:
        return max(items)
    return max(items, key=key)


class TypedList(Generic[T]):
    """List enforcing elements of a specific expected type."""

    def __init__(self, expected_type: type[T]) -> None:
        self.expected_type = expected_type
        self._data: list[T] = []

    def append(self, item: T) -> None:
        """Append item if it matches expected_type."""
        if not isinstance(item, self.expected_type):
            raise TypeError(f"Expected {self.expected_type.__name__}, got {type(item).__name__}.")
        self._data.append(item)

    def items(self) -> list[T]:
        """Return shallow copy of stored elements."""
        return list(self._data)

    def __len__(self) -> int:
        return len(self._data)