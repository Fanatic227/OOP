class Product:
    """Information Expert for product unit price and validation.

    Holds price data directly so no external class needs to inspect internal fields.
    """

    def __init__(self, name: str, price: float) -> None:
        """Initialize Product with non-empty name and non-negative price."""
        if not name or not name.strip():
            raise ValueError("Product name must be non-empty.")
        if price < 0:
            raise ValueError("Product price cannot be negative.")
        self.name = name.strip()
        self._price = float(price)

    def _line_amount(self, qty: int) -> float:
        """Compute unrounded line amount for a given quantity."""
        return self._price * qty


class OrderLine:
    """Information Expert for line subtotal using owned product and quantity.

    Has both product price access and quantity, making it the natural expert for subtotal.
    """

    def __init__(self, product: Product, qty: int) -> None:
        """Initialize OrderLine with Product and positive quantity."""
        if qty <= 0:
            raise ValueError("Quantity must be positive.")
        self._product = product
        self._qty = int(qty)

    def subtotal(self) -> float:
        """Return subtotal for this order line."""
        return round(self._product._line_amount(self._qty), 2)


class Order:
    """Information Expert for order total using owned lines and discount percentage.

    Possesses all order lines and discount_pct, so it calculates total without a calculator.
    """

    def __init__(self, discount_pct: float = 0.0) -> None:
        """Initialize Order with discount percentage in range [0, 100]."""
        if not (0.0 <= discount_pct <= 100.0):
            raise ValueError("Discount percentage must be between 0 and 100.")
        self._discount_pct = float(discount_pct)
        self._lines: list[OrderLine] = []

    def add_line(self, line: OrderLine) -> None:
        """Append an OrderLine to the order."""
        self._lines.append(line)

    def total(self) -> float:
        """Return discounted order total across all lines."""
        raw_sum = sum(line.subtotal() for line in self._lines)
        discounted = raw_sum * (1.0 - self._discount_pct / 100.0)
        return round(discounted, 2)