from abc import ABC, abstractmethod


class Observer(ABC):
    """Observer pattern subscriber interface for stock price updates."""

    @abstractmethod
    def update(self, symbol: str, price: float) -> None:
        """Receive notification about updated stock price."""


class Stock:
    """Observer pattern subject notifying attached observers on price changes."""

    def __init__(self, symbol: str, price: float) -> None:
        """Initialize Stock with non-empty symbol and non-negative price."""
        if not symbol or not symbol.strip():
            raise ValueError("Symbol must be non-empty.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        self.symbol = symbol.strip().upper()
        self._price = float(price)
        self._observers: list[Observer] = []

    @property
    def price(self) -> float:
        """Return current stock price."""
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        """Update price and notify attached observers."""
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self._price = float(value)
        for obs in list(self._observers):
            obs.update(self.symbol, self._price)

    def attach(self, observer: Observer) -> None:
        """Subscribe observer if not already attached."""
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        """Unsubscribe observer if currently attached."""
        if observer in self._observers:
            self._observers.remove(observer)


class PriceLogger(Observer):
    """Observer recording full price update history."""

    def __init__(self) -> None:
        """Initialize history log."""
        self.history: list[tuple[str, float]] = []

    def update(self, symbol: str, price: float) -> None:
        """Record price tick."""
        self.history.append((symbol, price))


class AlertObserver(Observer):
    """Observer triggering alerts when price exceeds threshold."""

    def __init__(self, threshold: float) -> None:
        """Initialize alert threshold."""
        self.threshold = float(threshold)
        self.alerts: list[tuple[str, float]] = []

    def update(self, symbol: str, price: float) -> None:
        """Record alert if price > threshold."""
        if price > self.threshold:
            self.alerts.append((symbol, price))