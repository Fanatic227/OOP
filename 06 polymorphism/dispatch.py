from functools import singledispatch


@singledispatch
def describe(x: object) -> str:
    """Describe an object by type using singledispatch."""
    return f"other({type(x).__name__})"


@describe.register
def _(x: int) -> str:
    """Describe an integer."""
    return f"int({x})"


@describe.register
def _(x: float) -> str:
    """Describe a float."""
    return f"float({x})"


@describe.register
def _(x: str) -> str:
    """Describe a string."""
    return f"str(len={len(x)})"


@describe.register
def _(x: list) -> str:
    """Describe a list."""
    return f"list(len={len(x)})"


@describe.register
def _(x: dict) -> str:
    """Describe a dict."""
    return f"dict(keys={len(x)})"


class Calculator:
    """Calculator supporting polymorphic addition of numbers or strings."""

    def add(self, *args: int | float | str) -> int | float | str:
        """Sum numbers or concatenate strings."""
        if not args:
            return 0
        if all(isinstance(arg, str) for arg in args):
            return "".join(args)
        total: float = 0
        for arg in args:
            if isinstance(arg, bool) or not isinstance(arg, (int, float)):
                raise TypeError("Arguments must be all strings or all numbers.")
            total += arg
        return total