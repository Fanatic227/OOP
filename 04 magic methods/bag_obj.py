from collections.abc import Iterable, Iterator


class Bag:
    """Multiset supporting [], []=, len, in, +, ==, and iteration with duplicates."""

    def __init__(self, items: Iterable[object] | None = None) -> None:
        """Initialize Bag from optional iterable."""
        self._counts: dict[object, int] = {}
        if items is not None:
            if isinstance(items, (str, bytes)) or not isinstance(items, Iterable):
                raise ValueError("Items must be a non-string iterable or None.")
            for elem in items:
                self._check_hashable(elem)
                self._counts[elem] = self._counts.get(elem, 0) + 1

    @staticmethod
    def _check_hashable(item: object) -> None:
        """Ensure item is hashable."""
        try:
            hash(item)
        except TypeError as exc:
            raise ValueError("Item must be hashable.") from exc

    def __getitem__(self, item: object) -> int:
        """Return count of item (0 if absent)."""
        self._check_hashable(item)
        return self._counts.get(item, 0)

    def __setitem__(self, item: object, count: int) -> None:
        """Set count of item (removes if 0)."""
        self._check_hashable(item)
        if isinstance(count, bool) or not isinstance(count, int) or count < 0:
            raise ValueError("Count must be a non-negative integer.")
        if count == 0:
            self._counts.pop(item, None)
        else:
            self._counts[item] = count

    def __len__(self) -> int:
        """Return total count of all items."""
        return sum(self._counts.values())

    def __contains__(self, item: object) -> bool:
        """Check if item is present with count > 0."""
        try:
            hash(item)
        except TypeError:
            return False
        return self._counts.get(item, 0) > 0

    def __iter__(self) -> Iterator[object]:
        """Yield each element repeated by its count."""
        for elem, cnt in self._counts.items():
            for _ in range(cnt):
                yield elem

    def __add__(self, other: object) -> "Bag":
        """Return new Bag merging counts."""
        if not isinstance(other, Bag):
            return NotImplemented
        res = Bag()
        for elem, cnt in self._counts.items():
            res[elem] = res[elem] + cnt
        for elem, cnt in other._counts.items():
            res[elem] = res[elem] + cnt
        return res

    def __eq__(self, other: object) -> bool:
        """Check equality of bags."""
        return self._counts == other._counts if isinstance(other, Bag) else NotImplemented

    def __str__(self) -> str:
        """Return readable counts."""
        return f"Bag({self._counts})"

    def __repr__(self) -> str:
        """Return constructor representation."""
        return f"Bag({list(self)!r})"