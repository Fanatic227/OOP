from abc import ABC, abstractmethod


class InvalidTransition(Exception):
    """Raised when an order state transition is not permitted."""


class OrderState(ABC):
    """State pattern base class representing an order lifecycle state."""

    name: str

    @abstractmethod
    def pay(self, order: "Order") -> None:
        """Transition order to Paid."""

    @abstractmethod
    def ship(self, order: "Order") -> None:
        """Transition order to Shipped."""

    @abstractmethod
    def deliver(self, order: "Order") -> None:
        """Transition order to Delivered."""

    @abstractmethod
    def cancel(self, order: "Order") -> None:
        """Transition order to Cancelled."""


class NewState(OrderState):
    """Initial order state: can move to Paid or Cancelled."""

    name = "New"

    def pay(self, order: "Order") -> None:
        """Mark order as Paid."""
        order._set_state(PaidState())

    def ship(self, order: "Order") -> None:
        """Disallow shipping unpaid order."""
        raise InvalidTransition("Cannot ship unpaid order.")

    def deliver(self, order: "Order") -> None:
        """Disallow delivering unshipped order."""
        raise InvalidTransition("Cannot deliver unpaid order.")

    def cancel(self, order: "Order") -> None:
        """Cancel new order."""
        order._set_state(CancelledState())


class PaidState(OrderState):
    """Paid order state: can move to Shipped or Cancelled."""

    name = "Paid"

    def pay(self, order: "Order") -> None:
        """Disallow paying already paid order."""
        raise InvalidTransition("Order is already paid.")

    def ship(self, order: "Order") -> None:
        """Ship paid order."""
        order._set_state(ShippedState())

    def deliver(self, order: "Order") -> None:
        """Disallow direct delivery before shipping."""
        raise InvalidTransition("Cannot deliver before shipping.")

    def cancel(self, order: "Order") -> None:
        """Cancel paid order."""
        order._set_state(CancelledState())


class ShippedState(OrderState):
    """Shipped order state: can only transition to Delivered."""

    name = "Shipped"

    def pay(self, order: "Order") -> None:
        """Disallow payment in shipped state."""
        raise InvalidTransition("Order is already paid and shipped.")

    def ship(self, order: "Order") -> None:
        """Disallow shipping again."""
        raise InvalidTransition("Order is already shipped.")

    def deliver(self, order: "Order") -> None:
        """Deliver shipped order."""
        order._set_state(DeliveredState())

    def cancel(self, order: "Order") -> None:
        """Disallow cancelling shipped order."""
        raise InvalidTransition("Cannot cancel shipped order.")


class DeliveredState(OrderState):
    """Terminal delivered state."""

    name = "Delivered"

    def pay(self, order: "Order") -> None:
        """Disallow transition from Delivered."""
        raise InvalidTransition("Order is already delivered.")

    def ship(self, order: "Order") -> None:
        """Disallow transition from Delivered."""
        raise InvalidTransition("Order is already delivered.")

    def deliver(self, order: "Order") -> None:
        """Disallow transition from Delivered."""
        raise InvalidTransition("Order is already delivered.")

    def cancel(self, order: "Order") -> None:
        """Disallow cancelling delivered order."""
        raise InvalidTransition("Cannot cancel delivered order.")


class CancelledState(OrderState):
    """Terminal cancelled state."""

    name = "Cancelled"

    def pay(self, order: "Order") -> None:
        """Disallow transition from Cancelled."""
        raise InvalidTransition("Order is cancelled.")

    def ship(self, order: "Order") -> None:
        """Disallow transition from Cancelled."""
        raise InvalidTransition("Order is cancelled.")

    def deliver(self, order: "Order") -> None:
        """Disallow transition from Cancelled."""
        raise InvalidTransition("Order is cancelled.")

    def cancel(self, order: "Order") -> None:
        """Disallow cancelling again."""
        raise InvalidTransition("Order is already cancelled.")


class Order:
    """Context delegating state transitions to OrderState implementations."""

    def __init__(self, order_id: str) -> None:
        """Initialize Order in NewState."""
        self.order_id = order_id
        self._state: OrderState = NewState()

    @property
    def state(self) -> str:
        """Return current state name."""
        return self._state.name

    def _set_state(self, state: OrderState) -> None:
        """Switch active state object."""
        self._state = state

    def pay(self) -> None:
        """Trigger pay transition."""
        self._state.pay(self)

    def ship(self) -> None:
        """Trigger ship transition."""
        self._state.ship(self)

    def deliver(self) -> None:
        """Trigger deliver transition."""
        self._state.deliver(self)

    def cancel(self) -> None:
        """Trigger cancel transition."""
        self._state.cancel(self)