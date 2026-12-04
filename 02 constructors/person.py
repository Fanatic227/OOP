class Person:
    """Person with first name and last name, formatting and parsing helpers."""

    def __init__(self, first_name: str, last_name: str) -> None:
        """Initialize a Person with validated first and last names."""
        if not isinstance(first_name, str) or not first_name.strip():
            raise ValueError("First name must be a non-empty string.")
        if not isinstance(last_name, str) or not last_name.strip():
            raise ValueError("Last name must be a non-empty string.")

        self.first_name: str = first_name.strip()
        self.last_name: str = last_name.strip()

    @classmethod
    def from_full_name(cls, full_name: str) -> "Person":
        """Create a Person from a full name string containing first and last name."""
        if not isinstance(full_name, str) or not full_name.strip():
            raise ValueError("Full name must be a non-empty string.")

        parts = full_name.strip().split()
        if len(parts) < 2:
            raise ValueError("Full name must contain both first and last name.")

        return cls(parts[0], parts[-1])

    def full_name(self) -> str:
        """Return the person's full name as '<first_name> <last_name>'."""
        return f"{self.first_name} {self.last_name}"

    def initials(self) -> str:
        """Return initials in the format '<F>.<L>.'."""
        return f"{self.first_name[0].upper()}.{self.last_name[0].upper()}."


def demo() -> None:
    """Demonstrate Person initialization, parsing, full_name(), and initials()."""
    p1 = Person("Ivan", "Koval")
    p2 = Person.from_full_name("Olena Shevchenko")
    p3 = Person.from_full_name("   Maksym   Bondar   ")

    for p in (p1, p2, p3):
        print(f"Full: {p.full_name()} | Initials: {p.initials()}")


if __name__ == "__main__":
    demo()