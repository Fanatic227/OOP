class StackOverflowError(Exception):
    """Raised when pushing onto a full stack."""


class Stack:
    """LIFO stack implementation."""

    def __init__(self) -> None:
        self._items: list[object] = []

    def push(self, item: object) -> None:
        """Push an item onto the top of the stack."""
        self._items.append(item)

    def pop(self) -> object:
        """Pop and return the top item."""
        if not self._items:
            raise IndexError("Pop from empty stack.")
        return self._items.pop()

    def __len__(self) -> int:
        return len(self._items)


class LimitedStack(Stack):
    """Stack with a maximum capacity."""

    def __init__(self, max_size: int) -> None:
        super().__init__()
        if max_size < 0:
            raise ValueError("max_size cannot be negative.")
        self.max_size = max_size

    def push(self, item: object) -> None:
        if len(self) >= self.max_size:
            raise StackOverflowError(f"Stack reached max_size={self.max_size}.")
        super().push(item)


class CountingStack(Stack):
    """Stack tracking total push() calls."""

    def __init__(self) -> None:
        super().__init__()
        self.push_count = 0

    def push(self, item: object) -> None:
        self.push_count += 1
        super().push(item)