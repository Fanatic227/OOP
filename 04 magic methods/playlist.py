from collections.abc import Iterator


class Playlist:
    """Playlist supporting len, indexing/slicing, membership, iteration, bool, +, and +=."""

    def __init__(self, tracks: list[str] | tuple[str, ...] | None = None) -> None:
        """Initialize playlist with optional track names."""
        if tracks is None:
            self._tracks: list[str] = []
            return
        if not isinstance(tracks, (list, tuple)):
            raise ValueError("Tracks must be a list, tuple, or None.")
        self._tracks = [self._clean(t) for t in tracks]

    @staticmethod
    def _clean(track: object) -> str:
        """Validate non-empty track title."""
        if not isinstance(track, str) or not track.strip():
            raise ValueError("Track must be a non-empty string.")
        return track.strip()

    def __len__(self) -> int:
        """Return number of tracks."""
        return len(self._tracks)

    def __bool__(self) -> bool:
        """Return True if playlist is non-empty."""
        return bool(self._tracks)

    def __getitem__(self, idx: int | slice) -> str | list[str]:
        """Return track by index or list of tracks by slice."""
        if isinstance(idx, slice):
            return list(self._tracks[idx])
        if isinstance(idx, bool) or not isinstance(idx, int):
            raise ValueError("Index must be an int or slice.")
        return self._tracks[idx]

    def __contains__(self, item: object) -> bool:
        """Check if track is in playlist."""
        return isinstance(item, str) and item.strip() in self._tracks

    def __iter__(self) -> Iterator[str]:
        """Iterate over tracks."""
        return iter(self._tracks)

    def __add__(self, other: object) -> "Playlist":
        """Return new combined Playlist."""
        return Playlist(self._tracks + other._tracks) if isinstance(other, Playlist) else NotImplemented

    def __iadd__(self, track: object) -> "Playlist":
        """Append a single track in place."""
        self._tracks.append(self._clean(track))
        return self

    def __eq__(self, other: object) -> bool:
        """Check track list equality."""
        return self._tracks == other._tracks if isinstance(other, Playlist) else NotImplemented

    def __str__(self) -> str:
        """Return readable summary."""
        return f"Playlist({len(self._tracks)} tracks)"

    def __repr__(self) -> str:
        """Return constructor representation."""
        return f"Playlist({self._tracks!r})"