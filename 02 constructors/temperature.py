ABSOLUTE_ZERO_CELSIUS: float = -273.15


class Temperature:
    """Temperature value in degrees Celsius with conversion helpers."""

    def __init__(self, celsius: float) -> None:
        """Initialize temperature in Celsius after validating absolute zero."""
        if not Temperature.is_valid(celsius):
            raise ValueError(
                f"Temperature in Celsius must be >= {ABSOLUTE_ZERO_CELSIUS}."
            )
        self.celsius: float = float(celsius)

    @classmethod
    def from_fahrenheit(cls, fahrenheit: float) -> "Temperature":
        """Create a Temperature instance from degrees Fahrenheit."""
        if not isinstance(fahrenheit, (int, float)) or isinstance(fahrenheit, bool):
            raise ValueError("Fahrenheit temperature must be a number.")
        celsius = (float(fahrenheit) - 32.0) * 5.0 / 9.0
        return cls(celsius)

    @classmethod
    def from_kelvin(cls, kelvin: float) -> "Temperature":
        """Create a Temperature instance from Kelvin."""
        if not isinstance(kelvin, (int, float)) or isinstance(kelvin, bool):
            raise ValueError("Kelvin temperature must be a number.")
        celsius = float(kelvin) - 273.15
        return cls(celsius)

    def to_fahrenheit(self) -> float:
        """Convert the current Celsius temperature to degrees Fahrenheit."""
        return self.celsius * 9.0 / 5.0 + 32.0

    @staticmethod
    def is_valid(celsius: float) -> bool:
        """Return True if Celsius temperature is at or above absolute zero."""
        if not isinstance(celsius, (int, float)) or isinstance(celsius, bool):
            return False
        return float(celsius) >= ABSOLUTE_ZERO_CELSIUS


def demo() -> None:
    """Demonstrate Temperature creation, conversion, and validation."""
    t_room = Temperature(20.0)
    t_boiling = Temperature.from_fahrenheit(212.0)
    t_zero_k = Temperature.from_kelvin(0.0)

    print(f"Room: {t_room.celsius:.2f} C / {t_room.to_fahrenheit():.2f} F")
    print(f"Boiling: {t_boiling.celsius:.2f} C / {t_boiling.to_fahrenheit():.2f} F")
    print(f"Absolute zero: {t_zero_k.celsius:.2f} C / {t_zero_k.to_fahrenheit():.2f} F")
    print(f"Is 0 C valid: {Temperature.is_valid(0)}")
    print(f"Is -300 C valid: {Temperature.is_valid(-300)}")


if __name__ == "__main__":
    demo()