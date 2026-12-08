import copy


class Song:
    """Song item held inside a Playlist (aggregation)."""

    def __init__(self, title: str, artist: str) -> None:
        if not title or not title.strip():
            raise ValueError("Song title must be non-empty.")
        self.title = title.strip()
        self.artist = artist.strip()


class Playlist:
    """Playlist of Song objects supporting shallow and deep copies (aggregation)."""

    def __init__(self, name: str, songs: list[Song] | None = None) -> None:
        if not name or not name.strip():
            raise ValueError("Playlist name must be non-empty.")
        self.name = name.strip()
        self._songs: list[Song] = list(songs) if songs else []

    @property
    def songs(self) -> tuple[Song, ...]:
        """Return read-only tuple of songs."""
        return tuple(self._songs)

    def add(self, song: Song) -> None:
        """Add Song to playlist."""
        if not isinstance(song, Song):
            raise TypeError("Expected a Song instance.")
        self._songs.append(song)

    def shallow_copy(self) -> "Playlist":
        """Return shallow copy sharing Song references with original."""
        return Playlist(self.name, copy.copy(self._songs))

    def deep_copy(self) -> "Playlist":
        """Return deep copy cloning Song instances independently."""
        return Playlist(self.name, copy.deepcopy(self._songs))