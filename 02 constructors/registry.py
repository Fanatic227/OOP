class Registry:
    """Class-level registry tracking all created instances by name."""

    _items: list["Registry"] = []

    def __init__(self, name: str) -> None:
        """Initialize a named Registry item and register it at the class level."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Registry item name must be a non-empty string.")

        self.name: str = name.strip()
        type(self)._items.append(self)

    @classmethod
    def all(cls) -> list["Registry"]:
        """Return a shallow copy of all registered instances."""
        return list(cls._items)

    @classmethod
    def find(cls, name: str) -> "Registry | None":
        """Find and return the first registered instance matching name, or None."""
        if not isinstance(name, str) or not name.strip():
            return None
        target = name.strip()
        for item in cls._items:
            if item.name == target:
                return item
        return None

    @classmethod
    def clear(cls) -> None:
        """Remove all registered instances from the registry."""
        cls._items.clear()


def demo() -> None:
    """Demonstrate Registry creation, listing, lookup, and clearing."""
    Registry.clear()
    r1 = Registry("service_a")
    r2 = Registry("service_b")
    r3 = Registry("service_c")

    print("All count:", len(Registry.all()), "| names:", [x.name for x in Registry.all()])
    found = Registry.find("service_b")
    print("Found:", found.name if found else None, "| is r2:", found is r2)

    Registry.clear()
    print("After clear:", Registry.all())


if __name__ == "__main__":
    demo()