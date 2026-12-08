class OrderLine:
    """Order line owned by an Order (composition)."""

    def __init__(self, product: str, unit_price: float, qty: int) -> None:
        if not product or not product.strip():
            raise ValueError("Product name must be non-empty.")
        if unit_price < 0:
            raise ValueError("Unit price cannot be negative.")
        if qty <= 0:
            raise ValueError("Quantity must be positive.")
        self.product = product.strip()
        self.unit_price = float(unit_price)
        self._qty = int(qty)

    @property
    def qty(self) -> int:
        """Return item quantity."""
        return self._qty

    @property
    def subtotal(self) -> float:
        """Return line total price."""
        return self.unit_price * self._qty

    def _add_qty(self, extra_qty: int) -> None:
        """Increase quantity internally."""
        if extra_qty <= 0:
            raise ValueError("Quantity must be positive.")
        self._qty += int(extra_qty)


class Order:
    """Order owning OrderLine items created internally (composition)."""

    def __init__(self) -> None:
        self._lines: list[OrderLine] = []

    def add(self, product: str, qty: int, unit_price: float = 10.0) -> None:
        """Add item to order, merging quantities for identical product name."""
        if qty <= 0:
            raise ValueError("Quantity must be positive.")
        for line in self._lines:
            if line.product == product.strip():
                line._add_qty(qty)
                return
        self._lines.append(OrderLine(product, unit_price, qty))

    def total(self) -> float:
        """Return total amount of the order."""
        return sum(line.subtotal for line in self._lines)

    def lines(self) -> tuple[OrderLine, ...]:
        """Return read-only tuple of order lines."""
        return tuple(self._lines)