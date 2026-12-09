import copy


class DatabaseError(Exception):
    """Base exception for database errors."""


class Database:
    """Simple key-value store supporting transactional rollback."""

    def __init__(self, data: dict[str, object] | None = None) -> None:
        self.data: dict[str, object] = dict(data) if data is not None else {}

    def transaction(self) -> "Transaction":
        """Create a new Transaction context manager for this database."""
        return Transaction(self)


class Transaction:
    """Context manager rolling back changes on error without suppressing exceptions."""

    def __init__(self, db: Database) -> None:
        self.db = db
        self._snapshot: dict[str, object] | None = None

    def __enter__(self) -> dict[str, object]:
        """Take snapshot of database data before entering block."""
        self._snapshot = copy.deepcopy(self.db.data)
        return self.db.data

    def __exit__(self, exc_type: type[BaseException] | None, exc_val: BaseException | None, exc_tb: object) -> bool:
        """Restore snapshot if an exception occurred; never suppress exceptions."""
        if exc_type is not None and self._snapshot is not None:
            self.db.data = self._snapshot
        return False