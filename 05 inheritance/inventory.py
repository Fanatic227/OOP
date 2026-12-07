class Item:
    """Base game item."""

    def __init__(self, name: str, weight: float) -> None:
        if not name or not name.strip():
            raise ValueError("Item name must be non-empty.")
        if weight < 0:
            raise ValueError("Item weight cannot be negative.")
        self.name = name.strip()
        self.weight = float(weight)


class Weapon(Item):
    """Weapon dealing damage."""

    def __init__(self, name: str, weight: float, damage: int) -> None:
        super().__init__(name, weight)
        if damage < 0:
            raise ValueError("Damage cannot be negative.")
        self.damage = damage


class Potion(Item):
    """Potion restoring health."""

    def __init__(self, name: str, weight: float, heal: int) -> None:
        super().__init__(name, weight)
        if heal < 0:
            raise ValueError("Heal value cannot be negative.")
        self.heal = heal


class Armor(Item):
    """Armor providing defense."""

    def __init__(self, name: str, weight: float, defense: int) -> None:
        super().__init__(name, weight)
        if defense < 0:
            raise ValueError("Defense cannot be negative.")
        self.defense = defense


class Inventory:
    """Container managing game items."""

    def __init__(self) -> None:
        self._items: list[Item] = []

    def add(self, item: Item) -> None:
        """Add an Item instance to inventory."""
        if not isinstance(item, Item):
            raise TypeError("Expected an Item instance.")
        self._items.append(item)

    def total_weight(self) -> float:
        """Return total weight of all items."""
        return sum(item.weight for item in self._items)

    def of_type(self, cls: type[Item]) -> list[Item]:
        """Return items matching cls using isinstance."""
        return [item for item in self._items if isinstance(item, cls)]

    def strongest_weapon(self) -> Weapon | None:
        """Return the Weapon with highest damage, or None if none exist."""
        weapons = [item for item in self._items if isinstance(item, Weapon)]
        if not weapons:
            return None
        return max(weapons, key=lambda w: w.damage)