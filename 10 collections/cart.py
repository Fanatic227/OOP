from dataclasses import dataclass, field


@dataclass
class CartItem:
    """Line item inside a shopping cart."""

    name: str
    price: float
    qty: int

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Item name must be non-empty.")
        if self.price < 0:
            raise ValueError("Item price cannot be negative.")
        if self.qty <= 0:
            raise ValueError("Item quantity must be positive.")
        self.name = self.name.strip()
        self.price = float(self.price)
        self.qty = int(self.qty)

    @property
    def subtotal(self) -> float:
        """Return total price for this cart item."""
        return self.price * self.qty


@dataclass
class Cart:
    """Shopping cart owning an isolated list of CartItem entries."""

    items: list[CartItem] = field(default_factory=list)

    def add(self, name: str, price: float, qty: int) -> None:
        """Add item to cart, merging quantities for identical item name."""
        clean_name = name.strip() if isinstance(name, str) else ""
        for item in self.items:
            if item.name == clean_name:
                if item.price != float(price):
                    raise ValueError("Price mismatch for existing item.")
                if qty <= 0:
                    raise ValueError("Item quantity must be positive.")
                item.qty += int(qty)
                return
        self.items.append(CartItem(clean_name, price, qty))

    def total(self) -> float:
        """Return total cost of all items in cart."""
        return sum(item.subtotal for item in self.items)