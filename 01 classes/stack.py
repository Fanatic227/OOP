from typing import Optional
class Stack:
    """LIFO stack of integers."""

    def __init__(self) -> None:
        self._items: list[int] = []

    @staticmethod
    def _validate_int(value: int) -> int:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Stack item must be an integer (int).")
        return value

    def push(self, x: int) -> None:
        """Push integer x onto the top of the stack."""
        self._items.append(self._validate_int(x))

    def pop(self) -> Optional[int]:
        """Pop and return the top item, or None if the stack is empty."""
        if not self._items:
            return None
        return self._items.pop()

    def peek(self) -> Optional[int]:
        """Return the top item without removing it, or None if empty."""
        if not self._items:
            return None
        return self._items[-1]

    def size(self) -> int:
        """Return the number of items in the stack."""
        return len(self._items)

    def is_empty(self) -> bool:
        """Return True if the stack is empty."""
        return len(self._items) == 0
