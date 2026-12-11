from abc import ABC, abstractmethod


class Printer(ABC):
    """Segregated interface for printing."""

    @abstractmethod
    def print_doc(self, text: str) -> str:
        """Print document text."""


class Scanner(ABC):
    """Segregated interface for scanning."""

    @abstractmethod
    def scan_doc(self) -> str:
        """Scan document and return text."""


class FaxSender(ABC):
    """Segregated interface for faxing."""

    @abstractmethod
    def send_fax(self, number: str, text: str) -> str:
        """Send fax to target number."""


class OldPrinter(Printer):
    """Printer supporting only print_doc."""

    def print_doc(self, text: str) -> str:
        """Print text on OldPrinter."""
        return f"OldPrinter: {text}"


class MultiFunction(Printer, Scanner, FaxSender):
    """Multi-function device supporting printing, scanning, and faxing."""

    def print_doc(self, text: str) -> str:
        """Print text on MultiFunction device."""
        return f"MFP print: {text}"

    def scan_doc(self) -> str:
        """Scan document on MultiFunction device."""
        return "MFP scanned"

    def send_fax(self, number: str, text: str) -> str:
        """Send fax on MultiFunction device."""
        return f"MFP fax to {number}: {text}"


def run_print_job(printer: Printer, text: str) -> str:
    """Run print job using only Printer interface."""
    return printer.print_doc(text)