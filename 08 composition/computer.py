class Part:
    """Hardware component with name, specification, and price."""

    def __init__(self, name: str, spec_info: str, price: float) -> None:
        if not name or not name.strip():
            raise ValueError("Part name must be non-empty.")
        if not spec_info or not spec_info.strip():
            raise ValueError("Part specification must be non-empty.")
        if price < 0:
            raise ValueError("Part price cannot be negative.")
        self.name = name.strip()
        self.spec_info = spec_info.strip()
        self.price = float(price)

    def describe(self) -> str:
        """Return formatted component summary."""
        return f"{self.name} ({self.spec_info}): {self.price:.2f}"


class CPU(Part):
    """Processor component owned by Computer."""


class RAM(Part):
    """Memory module component owned by Computer."""


class Disk(Part):
    """Storage drive component owned by Computer."""


class Computer:
    """Computer owning CPU, RAM, and Disk parts created internally (composition)."""

    def __init__(
        self,
        cpu_spec: tuple[str, str, float],
        ram_spec: tuple[str, str, float],
        disk_spec: tuple[str, str, float],
    ) -> None:
        self._cpu = CPU(*cpu_spec)
        self._ram = RAM(*ram_spec)
        self._disk = Disk(*disk_spec)

    def total_price(self) -> float:
        """Return sum of prices of all internal parts."""
        return self._cpu.price + self._ram.price + self._disk.price

    def spec(self) -> str:
        """Return full computer specification string."""
        return " | ".join([self._cpu.describe(), self._ram.describe(), self._disk.describe()])