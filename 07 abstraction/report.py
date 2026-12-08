from abc import ABC, abstractmethod


class Report(ABC):
    """Template method base class for reports."""

    def build(self) -> str:
        """Build full report from header, rows, and footer."""
        parts = [self.header(), *self.rows(), self.footer()]
        return "\n".join(part for part in parts if part != "")

    @abstractmethod
    def header(self) -> str:
        """Return report header."""

    @abstractmethod
    def rows(self) -> list[str]:
        """Return report body lines."""

    def footer(self) -> str:
        """Return default report footer."""
        return "--- End of report ---"


class SalesReport(Report):
    """Sales report showing item totals and grand total in footer."""

    def __init__(self, sales: dict[str, float]) -> None:
        for item, amount in sales.items():
            if not item or not item.strip():
                raise ValueError("Item name must be non-empty.")
            if amount < 0:
                raise ValueError("Sale amount cannot be negative.")
        self.sales = {k.strip(): float(v) for k, v in sales.items()}

    def header(self) -> str:
        """Return sales report header."""
        return "SALES REPORT"

    def rows(self) -> list[str]:
        """Return formatted rows for each sold item."""
        return [f"{item}: {amount:.2f}" for item, amount in self.sales.items()]

    def footer(self) -> str:
        """Return total sum across all sales."""
        total = sum(self.sales.values())
        return f"Total: {total:.2f}"


class InventoryReport(Report):
    """Inventory report using default footer."""

    def __init__(self, stock: dict[str, int]) -> None:
        for item, qty in stock.items():
            if not item or not item.strip():
                raise ValueError("Item name must be non-empty.")
            if qty < 0:
                raise ValueError("Quantity cannot be negative.")
        self.stock = {k.strip(): int(v) for k, v in stock.items()}

    def header(self) -> str:
        """Return inventory report header."""
        return "INVENTORY REPORT"

    def rows(self) -> list[str]:
        """Return formatted rows for stock quantities."""
        return [f"{item}: {qty} pcs" for item, qty in self.stock.items()]