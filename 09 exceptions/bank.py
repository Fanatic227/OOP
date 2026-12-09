class BankError(Exception):
    """Base exception for banking errors."""


class InsufficientFundsError(BankError):
    """Raised when withdrawal exceeds current balance."""

    def __init__(self, balance: float, needed: float) -> None:
        self.balance = float(balance)
        self.needed = float(needed)
        super().__init__(f"Insufficient funds: balance={self.balance:.2f}, needed={self.needed:.2f}")


class AccountClosedError(BankError):
    """Raised when operating on a closed account."""

    def __init__(self, account_id: str) -> None:
        self.account_id = account_id
        super().__init__(f"Account {account_id!r} is closed.")


class Account:
    """Bank account supporting deposit, withdrawal, and closing."""

    def __init__(self, account_id: str, balance: float = 0.0) -> None:
        if not account_id or not account_id.strip():
            raise ValueError("Account id must be non-empty.")
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.account_id = account_id.strip()
        self.balance = float(balance)
        self.closed = False

    def _ensure_open(self) -> None:
        """Ensure account is open before performing operations."""
        if self.closed:
            raise AccountClosedError(self.account_id)

    def deposit(self, amount: float) -> float:
        """Deposit positive amount into account."""
        self._ensure_open()
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += float(amount)
        return self.balance

    def withdraw(self, amount: float) -> float:
        """Withdraw amount or raise InsufficientFundsError."""
        self._ensure_open()
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if float(amount) > self.balance:
            raise InsufficientFundsError(self.balance, float(amount))
        self.balance -= float(amount)
        return self.balance

    def close(self) -> None:
        """Close the account."""
        self.closed = True