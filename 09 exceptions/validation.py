class ValidationError(Exception):
    """Exception describing a field validation error."""

    def __init__(self, field: str, message: str) -> None:
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


def _check_fields(data: dict[str, object]) -> list[ValidationError]:
    """Validate user fields and return all ValidationError items."""
    errors: list[ValidationError] = []

    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        errors.append(ValidationError("name", "Name must be a non-empty string."))

    age = data.get("age")
    if isinstance(age, bool) or not isinstance(age, int) or not (0 <= age <= 150):
        errors.append(ValidationError("age", "Age must be an integer between 0 and 150."))

    email = data.get("email")
    if not isinstance(email, str) or "@" not in email:
        errors.append(ValidationError("email", "Email must contain '@'."))

    return errors


def validate_user(data: dict[str, object]) -> None:
    """Validate user data and raise the first ValidationError found."""
    errors = _check_fields(data)
    if errors:
        raise errors[0]


def collect_errors(data: dict[str, object]) -> list[ValidationError]:
    """Validate user data and return all ValidationError instances."""
    return _check_fields(data)