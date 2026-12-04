from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


class Money:
    """Monetary amount stored internally as an integer number of kopecks."""

    def __init__(self, kopecks: int) -> None:
        """Initialize Money from a non-negative integer amount in kopecks."""
        if isinstance(kopecks, bool) or not isinstance(kopecks, int) or kopecks < 0:
            raise ValueError("Kopecks must be a non-negative integer.")
        self.kopecks: int = kopecks

    @classmethod
    def from_float(cls, amount: float) -> "Money":
        """Create a Money instance from a floating-point hryvnia amount."""
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount < 0:
            raise ValueError("Amount must be a non-negative number.")

        dec_amount = Decimal(str(amount))
        kopecks_dec = (dec_amount * Decimal("100")).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
        return cls(int(kopecks_dec))

    @classmethod
    def from_string(cls, amount_str: str) -> "Money":
        """Create a Money instance from a string like '12.50'."""
        if not isinstance(amount_str, str) or not amount_str.strip():
            raise ValueError("Amount string must be a non-empty string.")

        normalized = amount_str.strip().replace(",", ".")
        try:
            dec_amount = Decimal(normalized)
        except InvalidOperation as exc:
            raise ValueError(f"Invalid money string: '{amount_str}'.") from exc

        if not dec_amount.is_finite() or dec_amount < 0:
            raise ValueError("Amount must be a non-negative finite number.")

        kopecks_dec = (dec_amount * Decimal("100")).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
        return cls(int(kopecks_dec))

    def to_float(self) -> float:
        """Convert the amount from kopecks to a float in hryvnias."""
        return self.kopecks / 100.0

    def __str__(self) -> str:
        """Format the monetary amount as '<uah>.<kop> грн'."""
        hryvnias = self.kopecks // 100
        kopecks = self.kopecks % 100
        return f"{hryvnias}.{kopecks:02d} грн"


def demo() -> None:
    """Demonstrate Money constructors, float conversion, and string formatting."""
    m1 = Money(1250)
    m2 = Money.from_float(99.95)
    m3 = Money.from_string("12.50")

    for m in (m1, m2, m3):
        print(f"kopecks={m.kopecks}, float={m.to_float():.2f}, str='{m}'")


if __name__ == "__main__":
    demo()  