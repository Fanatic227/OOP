from abc import ABC, abstractmethod


class Transport(ABC):
    """Abstract delivery transport for notifications."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Deliver message to recipient."""


class SmtpTransport(Transport):
    """SMTP transport recording sent email tuples."""

    def __init__(self, host: str = "smtp.local") -> None:
        self.host = host
        self.sent: list[tuple[str, str, str]] = []

    def send(self, recipient: str, message: str) -> None:
        """Send message via SMTP."""
        self.sent.append((self.host, recipient, message))


class FakeTransport(Transport):
    """Test double transport storing delivered messages in memory."""

    def __init__(self) -> None:
        self.messages: list[tuple[str, str]] = []

    def send(self, recipient: str, message: str) -> None:
        """Record recipient and message."""
        self.messages.append((recipient, message))


class Notifier:
    """Notifier using an injected Transport dependency (aggregation/DI)."""

    def __init__(self, transport: Transport) -> None:
        if not isinstance(transport, Transport):
            raise TypeError("Expected a Transport instance.")
        self._transport = transport

    def notify(self, recipient: str, message: str) -> None:
        """Send notification through configured transport."""
        if not recipient or not recipient.strip():
            raise ValueError("Recipient must be non-empty.")
        self._transport.send(recipient.strip(), message)