from abc import ABC, abstractmethod
from typing import TextIO


class Logger(ABC):
    """Abstract logger interface."""

    @abstractmethod
    def log(self, level: str, msg: str) -> None:
        """Write log message at given level."""


class ListLogger(Logger):
    """Logger storing entries in a list."""

    def __init__(self) -> None:
        self.entries: list[tuple[str, str]] = []

    def log(self, level: str, msg: str) -> None:
        """Append (level, msg) to entries."""
        self.entries.append((level, msg))


class StreamLogger(Logger):
    """Logger writing formatted lines to a stream."""

    def __init__(self, stream: TextIO) -> None:
        self.stream = stream

    def log(self, level: str, msg: str) -> None:
        """Write formatted log line to stream."""
        self.stream.write(f"[{level}] {msg}\n")


class NullLogger(Logger):
    """No-op logger discarding messages."""

    def log(self, level: str, msg: str) -> None:
        """Ignore log message."""


class OrderService:
    """Order processing service depending on Logger abstraction."""

    def __init__(self, logger: Logger) -> None:
        self.logger = logger

    def place_order(self, order_id: str, amount: float) -> bool:
        """Process order and log success or error."""
        if amount <= 0:
            self.logger.log("ERROR", f"Order {order_id} failed: invalid amount {amount}")
            return False
        self.logger.log("INFO", f"Order {order_id} placed for {amount:.2f}")
        return True