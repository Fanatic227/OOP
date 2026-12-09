from typing import Callable, Generic, TypeVar

T = TypeVar("T")
U = TypeVar("U")
E = TypeVar("E", bound=BaseException)


class ResultError(Exception):
    """Exception raised when unwrapping an Err Result."""

    def __init__(self, error: object) -> None:
        self.error = error
        super().__init__(f"Attempted to unwrap Err: {error!r}")


class Result(Generic[T, E]):
    """Result container representing either Ok(value) or Err(error)."""

    def __init__(self, value: T | None = None, error: E | None = None, is_ok: bool = True) -> None:
        self._value = value
        self._error = error
        self._is_ok = is_ok

    @classmethod
    def ok(cls, value: T) -> "Result[T, E]":
        """Construct successful Result."""
        return cls(value=value, error=None, is_ok=True)

    @classmethod
    def err(cls, error: E) -> "Result[T, E]":
        """Construct failed Result."""
        return cls(value=None, error=error, is_ok=False)

    def is_ok(self) -> bool:
        """Return True if Result is Ok."""
        return self._is_ok

    def map(self, fn: Callable[[T], U]) -> "Result[U, E]":
        """Transform Ok value using fn; pass Err through unchanged."""
        if not self._is_ok:
            return Result.err(self._error)  # type: ignore[arg-type]
        return Result.ok(fn(self._value))  # type: ignore[arg-type]

    def unwrap(self) -> T:
        """Return Ok value or raise ResultError."""
        if not self._is_ok:
            raise ResultError(self._error)
        return self._value  # type: ignore[return-value]

    def unwrap_or(self, default: T) -> T:
        """Return Ok value if ok, else return default."""
        return self._value if self._is_ok else default  # type: ignore[return-value]


def safe_div(a: float, b: float) -> Result[float, ZeroDivisionError]:
    """Divide a by b safely, returning Ok or Err(ZeroDivisionError)."""
    if b == 0:
        return Result.err(ZeroDivisionError("Division by zero."))
    return Result.ok(a / b)


def parse_int(s: str) -> Result[int, ValueError]:
    """Parse integer from string safely, returning Ok or Err(ValueError)."""
    try:
        return Result.ok(int(s.strip()))
    except ValueError as exc:
        return Result.err(exc)