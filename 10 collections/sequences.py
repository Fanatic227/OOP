class Fibonacci:
    """Single-pass iterator yielding the first n Fibonacci numbers."""

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n cannot be negative.")
        self.n = int(n)
        self._index = 0
        self._a = 0
        self._b = 1

    def __iter__(self) -> "Fibonacci":
        return self

    def __next__(self) -> int:
        if self._index >= self.n:
            raise StopIteration
        value = self._a
        self._a, self._b = self._b, self._a + self._b
        self._index += 1
        return value


class Countdown:
    """Repeatable iterable counting down from n to 1 on each new iteration."""

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n cannot be negative.")
        self.n = int(n)

    def __iter__(self):
        current = self.n
        while current >= 1:
            yield current
            current -= 1