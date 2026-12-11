class Invoice:
    """Domain entity holding invoice number and amount without persistence logic.

    Keeps persistence out of the domain class to preserve clarity and low coupling.
    """

    def __init__(self, number: str, amount: float) -> None:
        """Initialize Invoice with non-empty number and non-negative amount."""
        if not number or not number.strip():
            raise ValueError("Invoice number must be non-empty.")
        if amount < 0:
            raise ValueError("Invoice amount cannot be negative.")
        self.number = number.strip()
        self.amount = float(amount)


class InvoiceRepository:
    """Pure Fabrication managing storage and queries for Invoice objects.

    Created as an artificial coordinator class because persistence does not fit Invoice.
    """

    def __init__(self) -> None:
        """Initialize repository storage keyed by invoice number."""
        self._records: dict[str, Invoice] = {}

    def save(self, invoice: Invoice) -> None:
        """Save invoice, replacing existing record with the same number."""
        self._records[invoice.number] = invoice

    def find(self, number: str) -> Invoice | None:
        """Find invoice by number or return None when absent."""
        return self._records.get(number.strip())

    def total_amount(self) -> float:
        """Return sum of amounts across all stored invoices."""
        return round(sum(inv.amount for inv in self._records.values()), 2)