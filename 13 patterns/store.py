from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """Product with title, net price, and VAT rate."""

    title: str
    net_price: float
    vat_rate: float

    def gross_price(self) -> float:
        """Return price including VAT."""
        return round(self.net_price * (1.0 + self.vat_rate), 2)


class ProductFactory:
    """Factory pattern: creates books (5% VAT) and electronics (20% VAT)."""

    def create(self, kind: str, title: str, net_price: float) -> Product:
        """Create Product for 'book' or 'electronics'."""
        if net_price < 0:
            raise ValueError("Price cannot be negative.")
        clean_kind = kind.strip().lower()
        if clean_kind == "book":
            return Product(title=title, net_price=float(net_price), vat_rate=0.05)
        if clean_kind == "electronics":
            return Product(title=title, net_price=float(net_price), vat_rate=0.20)
        raise ValueError(f"Unsupported product kind: {kind!r}")


class CartObserver(ABC):
    """Observer pattern interface receiving cart change events."""

    @abstractmethod
    def on_cart_change(self, event: str, product: Product) -> None:
        """Handle cart event."""


class Cart:
    """Subject holding items and notifying observers on add/remove."""

    def __init__(self) -> None:
        """Initialize empty cart and observers list."""
        self.items: list[Product] = []
        self._observers: list[CartObserver] = []

    def attach(self, observer: CartObserver) -> None:
        """Attach cart observer."""
        if observer not in self._observers:
            self._observers.append(observer)

    def _notify(self, event: str, product: Product) -> None:
        """Notify all attached observers."""
        for obs in list(self._observers):
            obs.on_cart_change(event, product)

    def add_product(self, product: Product) -> None:
        """Add product and notify observers."""
        self.items.append(product)
        self._notify("added", product)

    def remove_product(self, product: Product) -> Product:
        """Remove product and notify observers."""
        self.items.remove(product)
        self._notify("removed", product)
        return product


class DiscountStrategy(ABC):
    """Strategy pattern interface for cart discounts."""

    @abstractmethod
    def apply(self, subtotal: float) -> float:
        """Return discounted amount."""


class NoDiscount(DiscountStrategy):
    """Strategy with zero discount."""

    def apply(self, subtotal: float) -> float:
        """Return unchanged subtotal."""
        return round(subtotal, 2)


class TenPercentDiscount(DiscountStrategy):
    """Strategy applying 10% discount."""

    def apply(self, subtotal: float) -> float:
        """Return subtotal minus 10%."""
        return round(subtotal * 0.90, 2)


class PriceComponent(ABC):
    """Decorator pattern component for checkout pricing."""

    @abstractmethod
    def total(self) -> float:
        """Return final checkout total."""


class CartCheckout(PriceComponent):
    """Base checkout calculation combining Cart and DiscountStrategy."""

    def __init__(self, cart: Cart, discount: DiscountStrategy) -> None:
        """Initialize checkout with cart and discount strategy."""
        self._cart = cart
        self._discount = discount

    def total(self) -> float:
        """Compute discounted gross sum of items in cart."""
        gross = sum(item.gross_price() for item in self._cart.items)
        return self._discount.apply(gross)


class GiftWrapDecorator(PriceComponent):
    """Decorator adding optional gift wrapping fee."""

    def __init__(self, inner: PriceComponent, wrap_fee: float = 25.0) -> None:
        """Initialize gift wrap decorator with fee."""
        self._inner = inner
        self._wrap_fee = float(wrap_fee)

    def total(self) -> float:
        """Return inner total plus gift wrap fee."""
        return round(self._inner.total() + self._wrap_fee, 2)


class CartCommand(ABC):
    """Command pattern interface for cart actions."""

    @abstractmethod
    def execute(self) -> None:
        """Execute cart action."""

    @abstractmethod
    def undo(self) -> None:
        """Undo cart action."""


class AddItemCommand(CartCommand):
    """Command adding a Product to Cart."""

    def __init__(self, cart: Cart, product: Product) -> None:
        """Initialize add command."""
        self._cart = cart
        self._product = product

    def execute(self) -> None:
        """Add product to cart."""
        self._cart.add_product(self._product)

    def undo(self) -> None:
        """Remove added product from cart."""
        self._cart.remove_product(self._product)


class RemoveItemCommand(CartCommand):
    """Command removing a Product from Cart."""

    def __init__(self, cart: Cart, product: Product) -> None:
        """Initialize remove command."""
        self._cart = cart
        self._product = product

    def execute(self) -> None:
        """Remove product from cart."""
        self._cart.remove_product(self._product)

    def undo(self) -> None:
        """Re-add removed product to cart."""
        self._cart.add_product(self._product)


class CommandHistory:
    """History invoker supporting execute and undo for cart commands."""

    def __init__(self) -> None:
        """Initialize executed commands stack."""
        self._stack: list[CartCommand] = []

    def execute(self, cmd: CartCommand) -> None:
        """Execute command and record it."""
        cmd.execute()
        self._stack.append(cmd)

    def undo(self) -> bool:
        """Undo last command if available."""
        if not self._stack:
            return False
        self._stack.pop().undo()
        return True