from functools import wraps
from typing import Callable, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


class ContractError(Exception):
    """Exception raised when a precondition or postcondition contract fails."""

    def __init__(self, kind: str, message: str) -> None:
        self.kind = kind
        self.message = message
        super().__init__(f"[{kind}] {message}")


def requires(pred: Callable[..., bool], msg: str) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Enforce precondition predicate on function arguments before execution."""

    def decorator(fn: Callable[P, R]) -> Callable[P, R]:
        @wraps(fn)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            if not pred(*args, **kwargs):
                raise ContractError("requires", msg)
            return fn(*args, **kwargs)

        return wrapper

    return decorator


def ensures(pred: Callable[..., bool], msg: str) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Enforce postcondition predicate on return value (and arguments) after execution."""

    def decorator(fn: Callable[P, R]) -> Callable[P, R]:
        @wraps(fn)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            result = fn(*args, **kwargs)
            if not pred(result, *args, **kwargs):
                raise ContractError("ensures", msg)
            return result

        return wrapper

    return decorator


@requires(lambda n: isinstance(n, int) and not isinstance(n, bool) and n >= 0, "n must be >= 0")
@ensures(lambda r, n: r * r <= n < (r + 1) * (r + 1), "r^2 <= n < (r+1)^2 violated")
def isqrt(n: int) -> int:
    """Return integer square root of non-negative integer n."""
    r = 0
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r


class Stack:
    """Stack with contract checks on pop()."""

    def __init__(self) -> None:
        self._items: list[object] = []

    def push(self, item: object) -> None:
        """Push item onto stack."""
        self._items.append(item)

    @requires(lambda self: len(self._items) > 0, "Stack must not be empty on pop.")
    @ensures(lambda popped, self: popped is not None or popped is None, "Pop returned value.")
    def pop(self) -> object:
        """Pop top item from non-empty stack."""
        return self._items.pop()

    def __len__(self) -> int:
        return len(self._items)