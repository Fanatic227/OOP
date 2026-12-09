from typing import Callable, TypeVar

T = TypeVar("T")
R = TypeVar("R")


class AppError(Exception):
    """Base application exception."""


class NotFoundError(AppError):
    """Raised when an entity is missing in repository."""

    def __init__(self, entity_id: int) -> None:
        self.entity_id = entity_id
        super().__init__(f"Entity with id={entity_id} not found.")


class UserNotFoundError(AppError):
    """Raised by UserService when a user is not found."""

    def __init__(self, user_id: int) -> None:
        self.user_id = user_id
        super().__init__(f"User with user_id={user_id} not found.")


class BatchError(AppError):
    """Raised when one or more items fail in process_all."""

    def __init__(self, errors: list[Exception]) -> None:
        self.errors = list(errors)
        super().__init__(f"Batch completed with {len(self.errors)} error(s).")


class Repository:
    """Data repository storing user records by id."""

    def __init__(self, users: dict[int, str] | None = None) -> None:
        self._users: dict[int, str] = dict(users) if users else {}

    def get(self, entity_id: int) -> str:
        """Return user name by id or raise NotFoundError."""
        if entity_id not in self._users:
            raise NotFoundError(entity_id)
        return self._users[entity_id]


class UserService:
    """Service layer translating repository NotFoundError into UserNotFoundError."""

    def __init__(self, repo: Repository) -> None:
        self.repo = repo

    def get_user(self, user_id: int) -> str:
        """Retrieve user name or raise chained UserNotFoundError."""
        try:
            return self.repo.get(user_id)
        except NotFoundError as exc:
            raise UserNotFoundError(user_id) from exc


def process_all(items: list[T], fn: Callable[[T], R]) -> list[R]:
    """Apply fn to all items; collect exceptions and raise BatchError at the end."""
    results: list[R] = []
    errors: list[Exception] = []
    for item in items:
        try:
            results.append(fn(item))
        except Exception as exc:  # noqa: BLE001
            errors.append(exc)
    if errors:
        raise BatchError(errors)
    return results