class Animal:
    """Base animal class."""

    def __init__(self, name: str) -> None:
        if not name or not name.strip():
            raise ValueError("Animal name must be non-empty.")
        self.name = name.strip()

    def speak(self) -> str:
        """Return sound made by the animal."""
        return "..."

    def intro(self) -> str:
        """Introduce the animal using its speak() method."""
        return f"{self.name} says {self.speak()}"


class Dog(Animal):
    """Dog subclass."""

    def __init__(self, name: str, breed: str = "mixed") -> None:
        super().__init__(name)
        self.breed = breed

    def speak(self) -> str:
        return "Woof!"

    def intro(self) -> str:
        return f"{super().intro()} (breed: {self.breed})"


class Cat(Animal):
    """Cat subclass."""

    def speak(self) -> str:
        return "Meow!"


class Cow(Animal):
    """Cow subclass."""

    def speak(self) -> str:
        return "Moo!"