from abc import ABC, abstractmethod


class Discount(ABC):
    """Abstract discount strategy open for extension without modifying callers."""

    @abstractmethod
    def apply(self, amount: float) -> float:
        """Return discounted amount."""

    @staticmethod
    def _check_amount(amount: float) -> float:
        """Validate non-negative amount."""
        if amount < 0:
            raise ValueError("Amount cannot be negative.")
        return float(amount)


class RegularDiscount(Discount):
    """Standard pricing with no discount."""

    def apply(self, amount: float) -> float:
        """Return original amount."""
        return self._check_amount(amount)


class VipDiscount(Discount):
    """VIP discount reducing price by 20%."""

    def apply(self, amount: float) -> float:
        """Return amount after 20% discount."""
        return round(self._check_amount(amount) * 0.80, 2)


class StudentDiscount(Discount):
    """Student discount reducing price by 15%."""

    def apply(self, amount: float) -> float:
        """Return amount after 15% discount."""
        return round(self._check_amount(amount) * 0.85, 2)


class EmployeeDiscount(Discount):
    """Employee discount reducing price by 25%."""

    def apply(self, amount: float) -> float:
        """Return amount after 25% discount."""
        return round(self._check_amount(amount) * 0.75, 2)


def price(discount: Discount, amount: float) -> float:
    """Compute final price using provided Discount strategy."""
    return discount.apply(amount)