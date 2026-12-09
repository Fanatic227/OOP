from typing import Callable, TypeVar

T = TypeVar("T")


class RetryError(Exception):
    """Exception raised when all retry attempts fail."""

    def __init__(self, attempts: int, errors: list[BaseException]) -> None:
        self.attempts = attempts
        self.errors = list(errors)
        super().__init__(f"Failed after {attempts} attempts with {len(self.errors)} errors.")


def retry(
    fn: Callable[[], T],
    attempts: int = 3,
    exceptions: tuple[type[BaseException], ...] = (Exception,),
) -> T:
    """Call fn until first success or raise RetryError after attempts."""
    if attempts <= 0:
        raise ValueError("Attempts must be positive.")
    caught: list[BaseException] = []
    for _ in range(attempts):
        try:
            return fn()
        except exceptions as exc:
            caught.append(exc)
    raise RetryError(attempts, caught)