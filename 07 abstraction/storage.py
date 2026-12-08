from abc import ABC, abstractmethod


class Storage(ABC):
    """Abstract key-value storage interface."""

    @abstractmethod
    def save(self, key: str, value: object) -> None:
        """Save value under key."""

    @abstractmethod
    def load(self, key: str) -> object:
        """Load value by key or raise KeyError."""

    @abstractmethod
    def delete(self, key: str) -> None:
        """Delete key or raise KeyError."""

    @abstractmethod
    def keys(self) -> list[str]:
        """Return list of stored keys."""


class MemoryStorage(Storage):
    """In-memory dictionary-backed storage."""

    def __init__(self) -> None:
        self._data: dict[str, object] = {}

    def save(self, key: str, value: object) -> None:
        """Save value in memory."""
        if not key:
            raise ValueError("Key must be non-empty.")
        self._data[key] = value

    def load(self, key: str) -> object:
        """Return stored value or raise KeyError."""
        if key not in self._data:
            raise KeyError(f"Key not found: {key!r}")
        return self._data[key]

    def delete(self, key: str) -> None:
        """Remove key from memory or raise KeyError."""
        if key not in self._data:
            raise KeyError(f"Key not found: {key!r}")
        del self._data[key]

    def keys(self) -> list[str]:
        """Return all stored keys."""
        return list(self._data.keys())


class CountingStorage(Storage):
    """Storage wrapper counting operation calls."""

    def __init__(self, inner: Storage) -> None:
        self.inner = inner
        self.counts: dict[str, int] = {"save": 0, "load": 0, "delete": 0, "keys": 0}

    def save(self, key: str, value: object) -> None:
        """Save value and increment save counter."""
        self.counts["save"] += 1
        self.inner.save(key, value)

    def load(self, key: str) -> object:
        """Load value and increment load counter."""
        self.counts["load"] += 1
        return self.inner.load(key)

    def delete(self, key: str) -> None:
        """Delete key and increment delete counter."""
        self.counts["delete"] += 1
        self.inner.delete(key)

    def keys(self) -> list[str]:
        """Return keys and increment keys counter."""
        self.counts["keys"] += 1
        return self.inner.keys()


def backup(src: Storage, dst: Storage) -> int:
    """Copy all entries from src storage to dst storage and return count."""
    copied = 0
    for key in src.keys():
        dst.save(key, src.load(key))
        copied += 1
    return copied