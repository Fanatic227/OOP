class Vehicle:
    """Base vehicle class."""

    def __init__(self, brand: str, speed: float) -> None:
        if not brand or not brand.strip():
            raise ValueError("Brand must be non-empty.")
        if speed < 0:
            raise ValueError("Speed cannot be negative.")
        self.brand = brand.strip()
        self.speed = speed

    def wheels(self) -> int:
        """Return number of wheels."""
        return 0

    def describe(self) -> str:
        """Describe the vehicle."""
        return f"{self.brand}: {self.speed} km/h, {self.wheels()} wheels"


class Car(Vehicle):
    """Four-wheeled car."""

    def __init__(self, brand: str, speed: float) -> None:
        super().__init__(brand, speed)

    def wheels(self) -> int:
        return 4

    def describe(self) -> str:
        return f"Car | {super().describe()}"


class Bike(Vehicle):
    """Two-wheeled bike."""

    def __init__(self, brand: str, speed: float) -> None:
        super().__init__(brand, speed)

    def wheels(self) -> int:
        return 2

    def describe(self) -> str:
        return f"Bike | {super().describe()}"


class Truck(Vehicle):
    """Six-wheeled truck with payload capacity."""

    def __init__(self, brand: str, speed: float, max_load_kg: float) -> None:
        super().__init__(brand, speed)
        if max_load_kg < 0:
            raise ValueError("Payload capacity cannot be negative.")
        self.max_load_kg = max_load_kg

    def wheels(self) -> int:
        return 6

    def describe(self) -> str:
        return f"Truck | {super().describe()}, max load {self.max_load_kg} kg"