class Temperature:
    """Temperature with validated celsius property and read/write fahrenheit property."""

    MIN_CELSIUS: float = -273.15

    def __init__(self, celsius: float = 0.0) -> None:
        """Initialize Temperature using the validated celsius property."""
        self._celsius: float = 0.0
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        """Return temperature in degrees Celsius."""
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        """Set temperature in Celsius, rejecting values below absolute zero."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Temperature must be a number.")
        numeric = float(value)
        if numeric < self.MIN_CELSIUS:
            raise ValueError(f"Temperature cannot be below {self.MIN_CELSIUS} C.")
        self._celsius = numeric

    @property
    def fahrenheit(self) -> float:
        """Return temperature converted to degrees Fahrenheit."""
        return self._celsius * 9.0 / 5.0 + 32.0

    @fahrenheit.setter
    def fahrenheit(self, value: float) -> None:
        """Set temperature from Fahrenheit, validating against absolute zero."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Temperature must be a number.")
        celsius_value = (float(value) - 32.0) * 5.0 / 9.0
        self.celsius = celsius_value