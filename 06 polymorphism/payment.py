from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    """Abstract payment method."""

    @abstractmethod
    def pay(self, amount: float) -> tuple[float, float]:
        """Return (charged_amount, fee) for a payment amount."""

    @staticmethod
    def _validate(amount: float) -> float:
        """Validate positive payment amount."""
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        return float(amount)


class Card(PaymentMethod):
    """Card payment with 1.5% fee."""

    FEE_RATE = 0.015

    def pay(self, amount: float) -> tuple[float, float]:
        """Charge amount with 1.5% card fee."""
        val = self._validate(amount)
        fee = round(val * self.FEE_RATE, 4)
        return round(val + fee, 4), fee


class PayPal(PaymentMethod):
    """PayPal payment with 3% + 5 UAH fee."""

    FEE_RATE = 0.03
    FIXED_FEE = 5.0

    def pay(self, amount: float) -> tuple[float, float]:
        """Charge amount with 3% plus fixed 5 UAH fee."""
        val = self._validate(amount)
        fee = round(val * self.FEE_RATE + self.FIXED_FEE, 4)
        return round(val + fee, 4), fee


class Crypto(PaymentMethod):
    """Crypto payment with 0.5% fee."""

    FEE_RATE = 0.005

    def pay(self, amount: float) -> tuple[float, float]:
        """Charge amount with 0.5% crypto fee."""
        val = self._validate(amount)
        fee = round(val * self.FEE_RATE, 4)
        return round(val + fee, 4), fee


def cheapest(methods: list[PaymentMethod], amount: float) -> PaymentMethod:
    """Return payment method with lowest fee for given amount."""
    if not methods:
        raise ValueError("Payment methods list must not be empty.")
    PaymentMethod._validate(amount)
    return min(methods, key=lambda m: m.pay(amount)[1])