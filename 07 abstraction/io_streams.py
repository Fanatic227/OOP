from abc import ABC, abstractmethod


class Readable(ABC):
    """Interface for readable sources."""

    @abstractmethod
    def read(self) -> str:
        """Read content from source."""


class Writable(ABC):
    """Interface for writable targets."""

    @abstractmethod
    def write(self, text: str) -> None:
        """Write text to target."""


class MemoryFile(Readable, Writable):
    """In-memory file supporting both reading and writing."""

    def __init__(self, content: str = "") -> None:
        self._content = content

    def read(self) -> str:
        """Return stored content."""
        return self._content

    def write(self, text: str) -> None:
        """Overwrite stored content with text."""
        self._content = text


class ReadOnlyFile(Readable):
    """Read-only file implementing only Readable."""

    def __init__(self, content: str) -> None:
        self._content = content

    def read(self) -> str:
        """Return read-only content."""
        return self._content


def copy(src: object, dst: object) -> None:
    """Copy text from Readable src to Writable dst."""
    if not isinstance(src, Readable):
        raise TypeError("Source must implement Readable.")
    if not isinstance(dst, Writable):
        raise TypeError("Destination must implement Writable.")
    dst.write(src.read())