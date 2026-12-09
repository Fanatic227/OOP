from collections.abc import Iterator, MutableMapping


class Inventory(MutableMapping[str, int]):
    """Mapping from SKU string to non-negative integer quantity."""

    def __init__(self, initial: dict[str, int] | None = None) -> None:
        self._items: dict[str, int] = {}
        if initial:
            for sku, qty in initial.items():
                self[sku] = qty

    @staticmethod
    def _validate_sku(sku: object) -> str:
        """Ensure SKU is a non-empty string."""
        if not isinstance(sku, str) or not sku.strip():
            raise ValueError("SKU must be a non-empty string.")
        return sku.strip()

    @staticmethod
    def _validate_qty(qty: object) -> int:
        """Ensure quantity is a non-negative integer (not a bool)."""
        if isinstance(qty, bool) or not isinstance(qty, int) or qty < 0:
            raise ValueError("Quantity must be a non-negative integer.")
        return qty

    def __getitem__(self, sku: str) -> int:
        clean_sku = self._validate_sku(sku)
        return self._items[clean_sku]

    def __setitem__(self, sku: str, qty: int) -> None:
        clean_sku = self._validate_sku(sku)
        self._items[clean_sku] = self._validate_qty(qty)

    def __delitem__(self, sku: str) -> None:
        clean_sku = self._validate_sku(sku)
        del self._items[clean_sku]

    def __iter__(self) -> Iterator[str]:
        return iter(self._items)

    def __len__(self) -> int:
        return len(self._items)

    def total(self) -> int:
        """Return sum of quantities across all SKUs."""
        return sum(self._items.values())