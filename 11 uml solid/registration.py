from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class User:
    """User registration data."""

    email: str
    age: int


class RegistrationError(Exception):
    """Raised when user registration fails validation or rules."""


class Validator(ABC):
    """Abstract validation rule."""

    @abstractmethod
    def validate(self, user: User) -> None:
        """Validate user or raise RegistrationError."""


class EmailValidator(Validator):
    """Validates email presence of '@' and domain dot."""

    def validate(self, user: User) -> None:
        """Check basic email syntax."""
        if "@" not in user.email or "." not in user.email.split("@")[-1]:
            raise RegistrationError("Invalid email.")


class AgeValidator(Validator):
    """Validates minimum user age."""

    def __init__(self, min_age: int = 18) -> None:
        self.min_age = min_age

    def validate(self, user: User) -> None:
        """Check user age >= min_age."""
        if user.age < self.min_age:
            raise RegistrationError("User is under minimum age.")


class DomainAllowlistValidator(Validator):
    """Rule added later without modifying existing classes."""

    def __init__(self, allowed_domains: set[str]) -> None:
        self.allowed_domains = {d.lower() for d in allowed_domains}

    def validate(self, user: User) -> None:
        """Ensure email domain is in allowed set."""
        domain = user.email.split("@")[-1].lower()
        if domain not in self.allowed_domains:
            raise RegistrationError("Email domain is not allowed.")


class UserRepository(ABC):
    """Abstract user store."""

    @abstractmethod
    def save(self, user: User) -> None:
        """Save user."""

    @abstractmethod
    def exists(self, email: str) -> bool:
        """Return True if email already exists."""


class Notifier(ABC):
    """Abstract notification sender."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Send message to recipient."""


class InMemoryUserRepository(UserRepository):
    """Fake/in-memory user repository."""

    def __init__(self) -> None:
        self._users: dict[str, User] = {}

    def save(self, user: User) -> None:
        """Store user in dictionary."""
        self._users[user.email] = user

    def exists(self, email: str) -> bool:
        """Check if email exists."""
        return email in self._users


class FakeNotifier(Notifier):
    """Fake notifier storing sent messages."""

    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    def send(self, recipient: str, message: str) -> None:
        """Record notification."""
        self.sent.append((recipient, message))


class RegistrationService:
    """Coordinates validators, repository, and notifier abstractions."""

    def __init__(
        self,
        validators: list[Validator],
        repo: UserRepository,
        notifier: Notifier,
    ) -> None:
        self.validators = list(validators)
        self.repo = repo
        self.notifier = notifier

    def register(self, user: User) -> None:
        """Validate user, save if unique, and send notification."""
        for rule in self.validators:
            rule.validate(user)
        if self.repo.exists(user.email):
            raise RegistrationError("Duplicate user email.")
        self.repo.save(user)
        self.notifier.send(user.email, "Registration complete")