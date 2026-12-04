class Pizza:
    """Configurable pizza with size, toppings list, fluent add(), and price calculation."""

    BASE_PRICES: dict[int, int] = {
        25: 120,
        30: 150,
        40: 210,
    }
    TOPPING_PRICE: int = 10

    def __init__(self, size: int = 30, toppings: list[str] | None = None) -> None:
        """Initialize a Pizza with a supported size and an isolated toppings copy."""
        if isinstance(size, bool) or not isinstance(size, int) or size not in self.BASE_PRICES:
            raise ValueError(f"Unsupported pizza size {size}. Allowed: {sorted(self.BASE_PRICES)}.")

        if toppings is None:
            validated_toppings: list[str] = []
        elif isinstance(toppings, list):
            validated_toppings = [self._validate_topping(t) for t in toppings]
        else:
            raise ValueError("Toppings must be a list of strings or None.")

        self.size: int = size
        self.toppings: list[str] = validated_toppings

    @staticmethod
    def _validate_topping(topping: str) -> str:
        """Validate and normalize a single topping name."""
        if not isinstance(topping, str) or not topping.strip():
            raise ValueError("Topping must be a non-empty string.")
        return topping.strip()

    def add(self, topping: str) -> "Pizza":
        """Add a topping to the pizza and return self for method chaining."""
        self.toppings.append(self._validate_topping(topping))
        return self

    def price(self) -> int:
        """Calculate total pizza price from base size price plus topping cost."""
        base_price = type(self).BASE_PRICES[self.size]
        return base_price + len(self.toppings) * type(self).TOPPING_PRICE


def demo() -> None:
    """Demonstrate Pizza fluent chaining, pricing, and independent topping lists."""
    p1 = Pizza().add("cheese").add("mushrooms")
    p2 = Pizza(size=40).add("pepperoni")
    p3 = Pizza(size=25, toppings=["olives"])

    print("p1:", p1.size, p1.toppings, "price=", p1.price())
    print("p2:", p2.size, p2.toppings, "price=", p2.price())
    print("p3:", p3.size, p3.toppings, "price=", p3.price())


if __name__ == "__main__":
    demo()