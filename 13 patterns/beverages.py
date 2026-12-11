from abc import ABC, abstractmethod


class Beverage(ABC):
    """Decorator pattern component interface for beverages."""

    @abstractmethod
    def description(self) -> str:
        """Return beverage description."""

    @abstractmethod
    def cost(self) -> float:
        """Return beverage cost."""


class Espresso(Beverage):
    """Concrete base beverage: Espresso."""

    def description(self) -> str:
        """Return Espresso description."""
        return "Espresso"

    def cost(self) -> float:
        """Return Espresso base cost."""
        return 40.0


class Tea(Beverage):
    """Concrete base beverage: Tea."""

    def description(self) -> str:
        """Return Tea description."""
        return "Tea"

    def cost(self) -> float:
        """Return Tea base cost."""
        return 30.0


class CondimentDecorator(Beverage):
    """Base decorator wrapping a Beverage component."""

    def __init__(self, beverage: Beverage) -> None:
        """Wrap target Beverage."""
        self._beverage = beverage


class Milk(CondimentDecorator):
    """Decorator adding milk to a Beverage."""

    def description(self) -> str:
        """Append Milk to description."""
        return f"{self._beverage.description()}, Milk"

    def cost(self) -> float:
        """Add Milk price."""
        return round(self._beverage.cost() + 10.0, 2)


class Sugar(CondimentDecorator):
    """Decorator adding sugar; can be stacked multiple times."""

    def description(self) -> str:
        """Append Sugar to description."""
        return f"{self._beverage.description()}, Sugar"

    def cost(self) -> float:
        """Add Sugar price."""
        return round(self._beverage.cost() + 5.0, 2)


class Caramel(CondimentDecorator):
    """Decorator adding caramel syrup to a Beverage."""

    def description(self) -> str:
        """Append Caramel to description."""
        return f"{self._beverage.description()}, Caramel"

    def cost(self) -> float:
        """Add Caramel price."""
        return round(self._beverage.cost() + 15.0, 2)