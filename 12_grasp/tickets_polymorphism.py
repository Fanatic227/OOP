from abc import ABC, abstractmethod
from typing import Iterable


class Ticket(ABC):
    """Polymorphism base for ticket pricing variants.

    Lets total() invoke final_price(base) uniformly without branching on type.
    """

    @abstractmethod
    def final_price(self, base: float) -> float:
        """Compute ticket price from base fare."""

    @staticmethod
    def _validate_base(base: float) -> float:
        """Ensure base fare is non-negative."""
        if base < 0:
            raise ValueError("Base price cannot be negative.")
        return float(base)


class Adult(Ticket):
    """Standard adult ticket paying 100% of base price."""

    def final_price(self, base: float) -> float:
        """Return full base price."""
        return round(self._validate_base(base), 2)


class Child(Ticket):
    """Child ticket with 50% discount."""

    def final_price(self, base: float) -> float:
        """Return 50% of base price."""
        return round(self._validate_base(base) * 0.50, 2)


class Senior(Ticket):
    """Senior ticket with 30% discount (70% of base price)."""

    def final_price(self, base: float) -> float:
        """Return 70% of base price."""
        return round(self._validate_base(base) * 0.70, 2)


class Group(Ticket):
    """Group ticket with 10% discount added without changing total()."""

    def __init__(self, size: int) -> None:
        """Initialize Group ticket with positive group size."""
        if size <= 0:
            raise ValueError("Group size must be positive.")
        self.size = int(size)

    def final_price(self, base: float) -> float:
        """Return total price for group with 10% discount."""
        validated = self._validate_base(base)
        return round(validated * self.size * 0.90, 2)


def total(tickets: Iterable[Ticket], base: float) -> float:
    """Sum ticket prices polymorphically without type checks."""
    if base < 0:
        raise ValueError("Base price cannot be negative.")
    return round(sum(t.final_price(base) for t in tickets), 2)