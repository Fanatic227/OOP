from abc import ABC, abstractmethod


class RateProvider(ABC):
    """Protected Variations boundary isolating currency rate lookup mechanisms.

    Shields Money and callers from changes in fixed, cached, or remote rate sources.
    """

    @abstractmethod
    def rate(self, source: str, target: str) -> float:
        """Return conversion multiplier from source currency to target currency."""


class FixedRates(RateProvider):
    """RateProvider backed by an in-memory currency pair map."""

    def __init__(self, rates: dict[tuple[str, str], float]) -> None:
        """Initialize FixedRates with normalized (SOURCE, TARGET) -> rate pairs."""
        self._rates: dict[tuple[str, str], float] = {}
        for (src, dst), mult in rates.items():
            if mult <= 0:
                raise ValueError("Exchange rate must be positive.")
            self._rates[(src.strip().upper(), dst.strip().upper())] = float(mult)

    def rate(self, source: str, target: str) -> float:
        """Return rate for currency pair or raise KeyError if missing."""
        key = (source.strip().upper(), target.strip().upper())
        if key[0] == key[1]:
            return 1.0
        if key not in self._rates:
            raise KeyError(f"Rate not found for {key[0]}->{key[1]}.")
        return self._rates[key]


class CachedRates(RateProvider):
    """Protected Variations caching wrapper tracking upstream calls.

    Caches rate lookups while counting how many times the wrapped provider is queried.
    """

    def __init__(self, provider: RateProvider) -> None:
        """Wrap another RateProvider with cache and call counter."""
        self._provider = provider
        self._cache: dict[tuple[str, str], float] = {}
        self.provider_calls: int = 0

    def rate(self, source: str, target: str) -> float:
        """Return cached rate if present, otherwise query wrapped provider."""
        key = (source.strip().upper(), target.strip().upper())
        if key not in self._cache:
            self.provider_calls += 1
            self._cache[key] = self._provider.rate(key[0], key[1])
        return self._cache[key]


class Money:
    """Monetary value supporting currency conversion via RateProvider."""

    def __init__(self, amount: float, currency: str) -> None:
        """Initialize Money with amount and non-empty currency code."""
        if not currency or not currency.strip():
            raise ValueError("Currency must be non-empty.")
        self.amount = float(amount)
        self.currency = currency.strip().upper()

    def convert(self, to: str, provider: RateProvider) -> "Money":
        """Convert this Money instance to target currency using provider."""
        target = to.strip().upper()
        if not target:
            raise ValueError("Target currency cannot be empty.")
        factor = provider.rate(self.currency, target)
        return Money(round(self.amount * factor, 2), target)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return self.amount == other.amount and self.currency == other.currency