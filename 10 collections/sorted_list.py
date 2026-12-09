import bisect
from typing import Generic, Iterator, TypeVar, overload

T = TypeVar("T")


class SortedList(Generic[T]):
    """Collection maintaining elements in ascending sorted order."""

    def __init__(self, iterable: list[T] | None = None) -> None:
        self._items: list[T] = []
        if iterable:
            for item in iterable:
                self.add(item)

    def add(self, value: T) -> None:
        """Insert value while keeping list sorted."""
        bisect.insort(self._items, value)

    def remove(self, value: T) -> None:
        """Remove first occurrence of value or raise ValueError if absent."""
        idx = bisect.bisect_left(self._items, value)
        if idx == len(self._items) or self._items[idx] != value:
            raise ValueError(f"{value!r} not in SortedList.")
        del self._items[idx]

    def __contains__(self, value: object) -> bool:
        idx = bisect.bisect_left(self._items, value)  # type: ignore[arg-type, type-var]
        return idx < len(self._items) and self._items[idx] == value

    def __len__(self) -> int:
        return len(self._items)

    @overload
    def __getitem__(self, index: int) -> T: ...

    @overload
    def __getitem__(self, index: slice) -> list[T]: ...

    def __getitem__(self, index: int | slice) -> T | list[T]:
        return self._items[index]

    def __iter__(self) -> Iterator[T]:
        return iter(self._items)

    def __repr__(self) -> str:
        return f"SortedList({self._items!r})"