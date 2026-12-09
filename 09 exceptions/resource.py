from contextlib import contextmanager
from typing import Iterator


class ResourceError(Exception):
    """Base exception for resource management errors."""


class Resource:
    """Context manager resource recording open/close events in a shared log."""

    def __init__(self, name: str, log: list[str], fail_on_close: bool = False) -> None:
        self.name = name
        self.log = log
        self.fail_on_close = fail_on_close

    def __enter__(self) -> "Resource":
        """Open resource and record event."""
        self.log.append(f"enter:{self.name}")
        return self

    def __exit__(self, exc_type: type[BaseException] | None, exc_val: BaseException | None, exc_tb: object) -> bool:
        """Close resource and record event; never suppress exceptions."""
        self.log.append(f"exit:{self.name}")
        if self.fail_on_close:
            raise ResourceError(f"Failed closing {self.name}")
        return False


@contextmanager
def opened(name: str, log: list[str]) -> Iterator[str]:
    """Context manager yielding resource name and logging open/close lifecycle."""
    log.append(f"open:{name}")
    try:
        yield name
    finally:
        log.append(f"close:{name}")