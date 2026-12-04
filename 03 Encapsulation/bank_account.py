from copy import deepcopy


class BankAccount:
    """Bank account with read-only balance and validated transaction history."""

    def __init__(self, owner: str, initial_balance: float = 0.0) -> None:
        """Initialize a BankAccount with an owner name and non-negative balance."""
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("Owner name must be a non-empty string.")
        if isinstance(initial_balance, bool) or not isinstance(initial_balance, (int, float)):
            raise ValueError("Initial balance must be a number.")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self._owner: str = owner.strip()
        self._balance: float = float(initial_balance)
        self._history: list[dict[str, float | str]] = []
        if self._balance > 0:
            self._history.append({"type": "initial", "amount": self._balance})

    @property
    def owner(self) -> str:
        """Return the account owner's name."""
        return self._owner

    @property
    def balance(self) -> float:
        """Return the current account balance (read-only)."""
        return self._balance

    def deposit(self, amount: float) -> float:
        """Add a positive amount to the balance and record the transaction."""
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Deposit amount must be a positive number.")

        self._balance += float(amount)
        self._history.append({"type": "deposit", "amount": float(amount)})
        return self._balance

    def withdraw(self, amount: float) -> float:
        """Withdraw a positive amount without dropping balance below zero."""
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Withdrawal amount must be a positive number.")
        if float(amount) > self._balance:
            raise ValueError("Insufficient funds: balance cannot go below zero.")

        self._balance -= float(amount)
        self._history.append({"type": "withdraw", "amount": float(amount)})
        return self._balance

    def history(self) -> list[dict[str, float | str]]:
        """Return a deep copy of the transaction history list."""
        return deepcopy(self._history)