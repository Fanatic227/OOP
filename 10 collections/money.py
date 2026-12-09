from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    """Immutable monetary amount with currency."""

    amount: float
    currency: str = "UAH"

    def __post_init__(self) -> None:
        if not self.currency or not self.currency.strip():
            raise ValueError("Currency must be non-empty.")
        object.__setattr__(self, "currency", self.currency.strip().upper())
        object.__setattr__(self, "amount", float(self.amount))

    def add(self, other: "Money") -> "Money":
        """Return a new Money instance with summed amount for matching currency."""
        if not isinstance(other, Money):
            raise TypeError("Expected a Money instance.")
        if self.currency != other.currency:
            raise ValueError(f"Currency mismatch: {self.currency} != {other.currency}")
        return Money(round(self.amount + other.amount, 4), self.currency)