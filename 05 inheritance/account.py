class Account:
    """Base bank account."""

    def __init__(self, balance: float = 0.0) -> None:
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.balance = float(balance)

    def withdraw(self, amount: float) -> float:
        """Withdraw funds if sufficient balance is available."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        return self.balance


class SavingsAccount(Account):
    """Account earning interest."""

    def __init__(self, balance: float, interest_rate: float) -> None:
        super().__init__(balance)
        if interest_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        self.interest_rate = float(interest_rate)

    def add_interest(self) -> float:
        """Apply interest to current balance."""
        self.balance += self.balance * self.interest_rate
        return self.balance


class CheckingAccount(Account):
    """Account allowing overdraft up to a fixed limit."""

    def __init__(self, balance: float, overdraft_limit: float = 0.0) -> None:
        super().__init__(balance)
        if overdraft_limit < 0:
            raise ValueError("Overdraft limit cannot be negative.")
        self.overdraft_limit = float(overdraft_limit)

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if self.balance - amount < -self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded.")
        self.balance -= amount
        return self.balance