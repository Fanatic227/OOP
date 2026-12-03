class Counter:
    """Integer counter starting at zero and never going below 0."""

    def __init__(self) -> None:
        self._value: int = 0

    def increment(self) -> int:
        """Increment the counter by 1 and return the updated value."""
        self._value += 1
        return self._value

    def decrement(self) -> int:
        """Decrement the counter by 1 (not below 0) and return the current value."""
        if self._value > 0:
            self._value -= 1
        return self._value

    def reset(self) -> None:
        """Reset the counter value to 0."""
        self._value = 0

    def value(self) -> int:
        """Return the current counter value."""
        return self._value