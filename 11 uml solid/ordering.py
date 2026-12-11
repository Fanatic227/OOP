from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Order:
    """Order entity."""

    order_id: str
    amount: float
    status: str = "created"


class OrderRepository(ABC):
    """Abstract repository interface for orders."""

    @abstractmethod
    def save(self, order: Order) -> None:
        """Persist order."""

    @abstractmethod
    def get(self, order_id: str) -> Order:
        """Retrieve order by id."""


class Notifier(ABC):
    """Abstract notification interface."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Send notification."""


class InMemoryRepository(OrderRepository):
    """In-memory order repository implementation."""

    def __init__(self) -> None:
        self._items: dict[str, Order] = {}

    def save(self, order: Order) -> None:
        """Save order in dictionary."""
        self._items[order.order_id] = order

    def get(self, order_id: str) -> Order:
        """Retrieve order or raise KeyError."""
        return self._items[order_id]


class FakeNotifier(Notifier):
    """Fake notifier storing sent notifications in a list."""

    def __init__(self) -> None:
        self.messages: list[tuple[str, str]] = []

    def send(self, recipient: str, message: str) -> None:
        """Record recipient and message."""
        self.messages.append((recipient, message))


class OrderService:
    """Order service depending on OrderRepository and Notifier abstractions."""

    def __init__(self, repo: OrderRepository, notifier: Notifier) -> None:
        self.repo = repo
        self.notifier = notifier

    def place(self, order_id: str, amount: float, recipient: str) -> Order:
        """Create, save, and notify about an order."""
        if amount <= 0:
            raise ValueError("Order amount must be positive.")
        order = Order(order_id=order_id, amount=float(amount), status="paid")
        self.repo.save(order)
        self.notifier.send(recipient, f"Order {order_id} placed: {amount:.2f}")
        return order