class Stack:
    """LIFO stack delegating storage to an internal list without inheritance (composition/delegation)."""

    def __init__(self) -> None:
        self._items: list[object] = []

    def push(self, item: object) -> None:
        """Push item onto top of stack."""
        self._items.append(item)

    def pop(self) -> object:
        """Pop and return top item; raise IndexError if empty."""
        if not self._items:
            raise IndexError("Pop from empty stack.")
        return self._items.pop()

    def peek(self) -> object:
        """Return top item without removing it; raise IndexError if empty."""
        if not self._items:
            raise IndexError("Peek from empty stack.")
        return self._items[-1]

    def size(self) -> int:
        """Return current number of items in stack."""
        return len(self._items)