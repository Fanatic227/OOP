from collections.abc import Sequence
from typing import overload


class Countdown(Sequence[int]):
    """Sequence counting down from n to 1."""

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n cannot be negative.")
        self.n = n

    def __len__(self) -> int:
        return self.n

    @overload
    def __getitem__(self, index: int) -> int: ...

    @overload
    def __getitem__(self, index: slice) -> Sequence[int]: ...

    def __getitem__(self, index: int | slice) -> int | Sequence[int]:
        if isinstance(index, slice):
            start, stop, step = index.indices(self.n)
            return [self.n - i for i in range(start, stop, step)]
        if index < 0:
            index += self.n
        if index < 0 or index >= self.n:
            raise IndexError("Countdown index out of range.")
        return self.n - index