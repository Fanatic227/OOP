from dataclasses import dataclass


@dataclass(frozen=True)
class Pizza:
    """Immutable pizza product constructed by PizzaBuilder."""

    size: str
    sauce: str
    toppings: tuple[str, ...] = ()


class PizzaBuilder:
    """Builder pattern: step-by-step construction of immutable Pizza."""

    def __init__(self) -> None:
        """Initialize builder with empty configuration."""
        self._size: str | None = None
        self._sauce: str | None = None
        self._toppings: list[str] = []

    def size(self, value: str) -> "PizzaBuilder":
        """Set required pizza size."""
        if not value or not value.strip():
            raise ValueError("Pizza size must be non-empty.")
        self._size = value.strip()
        return self

    def sauce(self, value: str) -> "PizzaBuilder":
        """Set required pizza sauce."""
        if not value or not value.strip():
            raise ValueError("Pizza sauce must be non-empty.")
        self._sauce = value.strip()
        return self

    def topping(self, name: str) -> "PizzaBuilder":
        """Add an optional topping."""
        if not name or not name.strip():
            raise ValueError("Topping name must be non-empty.")
        self._toppings.append(name.strip())
        return self

    def build(self) -> Pizza:
        """Validate required fields and build immutable Pizza."""
        if not self._size or not self._sauce:
            raise ValueError("Both size and sauce are required to build Pizza.")
        return Pizza(size=self._size, sauce=self._sauce, toppings=tuple(self._toppings))


class PizzaDirector:
    """Director orchestrating predefined Pizza recipes via PizzaBuilder."""

    def __init__(self, builder: PizzaBuilder) -> None:
        """Bind director to a PizzaBuilder."""
        self._builder = builder

    def margherita(self) -> Pizza:
        """Build classic Margherita pizza."""
        return (
            self._builder.size("medium")
            .sauce("tomato")
            .topping("mozzarella")
            .topping("basil")
            .build()
        )

    def pepperoni(self) -> Pizza:
        """Build Pepperoni pizza."""
        return (
            self._builder.size("large")
            .sauce("tomato")
            .topping("mozzarella")
            .topping("pepperoni")
            .build()
        )