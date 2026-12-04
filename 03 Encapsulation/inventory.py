class Inventory:
    """Warehouse inventory protecting internal item quantities via methods."""

    def __init__(self, initial_items: dict[str, int] | None = None) -> None:
        """Initialize an Inventory with optional initial non-negative item counts."""
        self._items: dict[str, int] = {}
        if initial_items is not None:
            if not isinstance(initial_items, dict):
                raise ValueError("Initial items must be a dictionary or None.")
            for name, qty in initial_items.items():
                self.add(name, qty)

    @staticmethod
    def _validate_name(name: str) -> str:
        """Validate and normalize a non-empty item name."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Item name must be a non-empty string.")
        return name.strip()

    @staticmethod
    def _validate_positive_qty(qty: int, action: str) -> int:
        """Validate that a quantity change is a positive integer."""
        if isinstance(qty, bool) or not isinstance(qty, int) or qty <= 0:
            raise ValueError(f"Quantity to {action} must be a positive integer.")
        return qty

    def add(self, name: str, qty: int) -> int:
        """Add qty units of item name and return its updated quantity."""
        clean_name = self._validate_name(name)
        valid_qty = self._validate_positive_qty(qty, "add")
        self._items[clean_name] = self._items.get(clean_name, 0) + valid_qty
        return self._items[clean_name]

    def remove(self, name: str, qty: int) -> int:
        """Remove up to available qty units of item name and return updated quantity."""
        clean_name = self._validate_name(name)
        valid_qty = self._validate_positive_qty(qty, "remove")
        available = self._items.get(clean_name, 0)
        if valid_qty > available:
            raise ValueError(
                f"Cannot remove {valid_qty} of '{clean_name}'; only {available} available."
            )
        remaining = available - valid_qty
        self._items[clean_name] = remaining
        return remaining

    def quantity(self, name: str) -> int:
        """Return current quantity for item name (0 if absent)."""
        clean_name = self._validate_name(name)
        return self._items.get(clean_name, 0)

    def items(self) -> dict[str, int]:
        """Return a shallow copy of the item-to-quantity mapping."""
        return dict(self._items)