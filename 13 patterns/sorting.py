from abc import ABC, abstractmethod
from typing import TypeVar

T = TypeVar("T")


class SortStrategy(ABC):
    """Strategy pattern interface for sorting algorithms."""

    @abstractmethod
    def sort(self, items: list[T]) -> list[T]:
        """Return sorted copy of items."""


class BubbleSort(SortStrategy):
    """Bubble sort strategy."""

    def sort(self, items: list[T]) -> list[T]:
        """Sort list using bubble sort."""
        arr = list(items)
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:  # type: ignore[operator]
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr


class InsertionSort(SortStrategy):
    """Insertion sort strategy."""

    def sort(self, items: list[T]) -> list[T]:
        """Sort list using insertion sort."""
        arr = list(items)
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > key:  # type: ignore[operator]
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr


class MergeSort(SortStrategy):
    """Merge sort strategy."""

    def sort(self, items: list[T]) -> list[T]:
        """Sort list using merge sort."""
        arr = list(items)
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = self.sort(arr[:mid])
        right = self.sort(arr[mid:])
        merged: list[T] = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:  # type: ignore[operator]
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged


class CountingSort(SortStrategy):
    """Extension strategy counting comparisons without modifying Sorter."""

    def __init__(self, inner: SortStrategy | None = None) -> None:
        """Initialize counting bubble sort wrapper."""
        self.comparisons: int = 0
        self._inner = inner

    def sort(self, items: list[T]) -> list[T]:
        """Sort items and record element comparisons."""
        self.comparisons = 0
        arr = list(items)
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                self.comparisons += 1
                if arr[j] > arr[j + 1]:  # type: ignore[operator]
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr


class Sorter:
    """Context delegating sorting to a swappable SortStrategy."""

    def __init__(self, strategy: SortStrategy) -> None:
        """Initialize Sorter with strategy."""
        self.strategy = strategy

    def set_strategy(self, strategy: SortStrategy) -> None:
        """Replace sorting strategy at runtime."""
        self.strategy = strategy

    def run(self, items: list[T]) -> list[T]:
        """Execute active strategy on items."""
        return self.strategy.sort(items)