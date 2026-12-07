from abc import ABC, abstractmethod


class Notifier(ABC):
    """Abstract notification sender."""

    @abstractmethod
    def send(self, to: str, text: str) -> str:
        """Send notification text to recipient."""


class EmailNotifier(Notifier):
    """Email notification sender."""

    def send(self, to: str, text: str) -> str:
        """Send email message."""
        return f"Email to {to}: {text}"


class SmsNotifier(Notifier):
    """SMS notification sender truncating text to 20 chars."""

    MAX_LEN = 20

    def send(self, to: str, text: str) -> str:
        """Send SMS message truncated to 20 characters."""
        trimmed = text[: self.MAX_LEN]
        return f"SMS to {to}: {trimmed}"


class PushNotifier(Notifier):
    """Push notification sender."""

    def send(self, to: str, text: str) -> str:
        """Send push notification."""
        return f"Push to {to}: {text}"


def broadcast(notifiers: list[Notifier], to: str, text: str) -> list[str]:
    """Send text to recipient through all notifiers and return results."""
    if not to or not to.strip():
        raise ValueError("Recipient must be non-empty.")
    return [notifier.send(to.strip(), text) for notifier in notifiers]