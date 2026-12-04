class Person:
    """Person with validated name and age properties and read-only is_adult flag."""

    MIN_AGE: int = 0
    MAX_AGE: int = 150
    ADULT_AGE: int = 18

    def __init__(self, name: str, age: int) -> None:
        """Initialize a Person with validated name and age."""
        self._name: str = ""
        self._age: int = 0
        self.name = name
        self.age = age

    @property
    def name(self) -> str:
        """Return the person's trimmed name."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """Set the person's name after stripping outer whitespace and checking non-empty."""
        if not isinstance(value, str):
            raise ValueError("Name must be a string.")
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Name cannot be empty or whitespace-only.")
        self._name = cleaned

    @property
    def age(self) -> int:
        """Return the person's age in years."""
        return self._age

    @age.setter
    def age(self, value: int) -> None:
        """Set the person's age within [0, 150]."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("Age must be an integer.")
        if value < self.MIN_AGE or value > self.MAX_AGE:
            raise ValueError(f"Age must be between {self.MIN_AGE} and {self.MAX_AGE}.")
        self._age = value

    @property
    def is_adult(self) -> bool:
        """Return True if the person is an adult (age >= 18)."""
        return self._age >= self.ADULT_AGE