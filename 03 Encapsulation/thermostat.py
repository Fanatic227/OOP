class Thermostat:
    """Thermostat with target temperature clamped to [min_t, max_t]."""

    def __init__(self, target: float = 20.0, min_t: float = 5.0, max_t: float = 35.0) -> None:
        """Initialize a Thermostat with validated bounds and clamped target temperature."""
        if (
            isinstance(min_t, bool)
            or isinstance(max_t, bool)
            or not isinstance(min_t, (int, float))
            or not isinstance(max_t, (int, float))
        ):
            raise ValueError("Bounds min_t and max_t must be numbers.")

        low = float(min_t)
        high = float(max_t)
        if low > high:
            raise ValueError("min_t cannot be greater than max_t.")

        self._min_t: float = low
        self._max_t: float = high
        self._target: float = low
        self.target = target

    @property
    def min_t(self) -> float:
        """Return the minimum allowed target temperature."""
        return self._min_t

    @property
    def max_t(self) -> float:
        """Return the maximum allowed target temperature."""
        return self._max_t

    @property
    def target(self) -> float:
        """Return the current target temperature."""
        return self._target

    @target.setter
    def target(self, value: float) -> None:
        """Set target temperature, clamping out-of-range values to [min_t, max_t]."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Target temperature must be a number.")

        numeric = float(value)
        if numeric < self._min_t:
            self._target = self._min_t
        elif numeric > self._max_t:
            self._target = self._max_t
        else:
            self._target = numeric

    def heating_needed(self, current: float) -> bool:
        """Return True if current temperature is below the target temperature."""
        if isinstance(current, bool) or not isinstance(current, (int, float)):
            raise ValueError("Current temperature must be a number.")
        return float(current) < self._target