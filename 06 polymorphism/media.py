from abc import ABC, abstractmethod


class Media(ABC):
    """Abstract media item."""

    def __init__(self, title: str, seconds: int) -> None:
        if not title or not title.strip():
            raise ValueError("Title must be non-empty.")
        if seconds < 0:
            raise ValueError("Duration cannot be negative.")
        self.title = title.strip()
        self.seconds = seconds

    def duration(self) -> int:
        """Return duration in seconds."""
        return self.seconds

    @abstractmethod
    def play(self) -> str:
        """Return playback description."""


class Song(Media):
    """Audio song."""

    def play(self) -> str:
        """Play song."""
        return f"Playing song: {self.title} ({self.seconds}s)"


class Podcast(Media):
    """Podcast episode."""

    def play(self) -> str:
        """Play podcast."""
        return f"Playing podcast: {self.title} ({self.seconds}s)"


class Video(Media):
    """Video clip."""

    def play(self) -> str:
        """Play video."""
        return f"Playing video: {self.title} ({self.seconds}s)"


class MediaQueue:
    """Queue of media items."""

    def __init__(self) -> None:
        self._items: list[Media] = []

    def add(self, item: Media) -> None:
        """Add media item to queue."""
        self._items.append(item)

    def total_duration(self) -> int:
        """Return total duration in seconds."""
        return sum(item.duration() for item in self._items)

    def play_all(self) -> list[str]:
        """Play all items in order and return log lines."""
        return [item.play() for item in self._items]