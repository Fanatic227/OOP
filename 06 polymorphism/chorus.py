class Duck:
    """Duck that can quote."""

    def quote(self) -> str:
        """Return duck quote."""
        return "Quack!"


class Robot:
    """Robot that can quote."""

    def quote(self) -> str:
        """Return robot quote."""
        return "01001001"


class Person:
    """Person that can quote."""

    def __init__(self, phrase: str) -> None:
        self.phrase = phrase

    def quote(self) -> str:
        """Return person quote."""
        return self.phrase


def chorus(objs: list[object]) -> list[str]:
    """Collect quotes from objects having a callable quote() method."""
    quotes: list[str] = []
    for obj in objs:
        quote_fn = getattr(obj, "quote", None)
        if callable(quote_fn):
            quotes.append(quote_fn())
    return quotes