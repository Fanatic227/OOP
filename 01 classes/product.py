import math


class Product:
    """Product with name, price, and percentage discount (0..100)."""

    def __init__(self, name: str, price: float, discount: float = 0.0) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name cannot be empty.")
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("Price must be a number.")
        if not math.isfinite(price) or price < 0:
            raise ValueError("Price cannot be negative or infinite.")

        self.name = name.strip()
        self.price = float(price)
        self.discount = 0.0
        self.set_discount(discount)

    def set_discount(self, p: float) -> None:
        """Set discount percentage within range 0 to 100."""
        if isinstance(p, bool) or not isinstance(p, (int, float)):
            raise TypeError("Discount must be a number.")
        if not math.isfinite(p) or not (0 <= p <= 100):
            raise ValueError("Discount must be between 0 and 100.")
        self.discount = float(p)

    def final_price(self) -> float:
        """Return single-unit price after applying discount."""
        return self.price * (1.0 - self.discount / 100.0)

    def total(self, qty: int) -> float:
        """Return total cost for qty units after discount."""
        if isinstance(qty, bool) or not isinstance(qty, int) or qty < 0:
            raise ValueError("Quantity qty must be a non-negative integer.")
        return self.final_price() * qty