class Money:
    """Money in minor units (cents/kopecks) with currency and sum() support."""

    def __init__(self, cents: int, currency: str = "UAH") -> None:
        """Initialize Money with integer minor units and non-empty currency."""
        if isinstance(cents, bool) or not isinstance(cents, int):
            raise ValueError("Cents must be an integer.")
        if not isinstance(currency, str) or not currency.strip():
            raise ValueError("Currency must be a non-empty string.")
        self._cents = cents
        self._currency = currency.strip().upper()

    @property
    def cents(self) -> int:
        """Return amount in cents/kopecks."""
        return self._cents

    @property
    def currency(self) -> str:
        """Return currency code."""
        return self._currency

    def _same_cur(self, other: "Money") -> None:
        """Ensure matching currencies."""
        if self._currency != other._currency:
            raise ValueError("Currencies must match.")

    def __bool__(self) -> bool:
        """Return True if non-zero."""
        return self._cents != 0

    def __add__(self, other: object) -> "Money":
        """Return new Money sum for matching currency."""
        if not isinstance(other, Money):
            return NotImplemented
        self._same_cur(other)
        return Money(self._cents + other._cents, self._currency)

    def __radd__(self, other: object) -> "Money":
        """Support sum(money_list) starting from 0."""
        return Money(self._cents, self._currency) if other == 0 else NotImplemented

    def __sub__(self, other: object) -> "Money":
        """Return new Money difference for matching currency."""
        if not isinstance(other, Money):
            return NotImplemented
        self._same_cur(other)
        return Money(self._cents - other._cents, self._currency)

    def __mul__(self, factor: object) -> "Money":
        """Multiply money by number."""
        if isinstance(factor, bool) or not isinstance(factor, (int, float)):
            return NotImplemented
        return Money(round(self._cents * float(factor)), self._currency)

    def __rmul__(self, factor: object) -> "Money":
        """Multiply money by number on the left."""
        return self.__mul__(factor)

    def __eq__(self, other: object) -> bool:
        """Check equality of cents and currency."""
        return (self._cents == other._cents and self._currency == other._currency) if isinstance(other, Money) else NotImplemented

    def __lt__(self, other: object) -> bool:
        """Check if self < other for same currency."""
        if not isinstance(other, Money):
            return NotImplemented
        self._same_cur(other)
        return self._cents < other._cents

    def __le__(self, other: object) -> bool:
        """Check if self <= other for same currency."""
        if not isinstance(other, Money):
            return NotImplemented
        self._same_cur(other)
        return self._cents <= other._cents

    def __gt__(self, other: object) -> bool:
        """Check if self > other for same currency."""
        if not isinstance(other, Money):
            return NotImplemented
        self._same_cur(other)
        return self._cents > other._cents

    def __ge__(self, other: object) -> bool:
        """Check if self >= other for same currency."""
        if not isinstance(other, Money):
            return NotImplemented
        self._same_cur(other)
        return self._cents >= other._cents

    def __str__(self) -> str:
        """Format amount as major.minor CURRENCY."""
        sign = "-" if self._cents < 0 else ""
        val = abs(self._cents)
        return f"{sign}{val // 100}.{val % 100:02d} {self._currency}"

    def __repr__(self) -> str:
        """Return constructor representation."""
        return f"Money({self._cents!r}, {self._currency!r})"