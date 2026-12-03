class LightSwitch:
    """Light switch with on/off state and a toggle counter."""

    def __init__(self, is_on: bool = False) -> None:
        if not isinstance(is_on, bool):
            raise TypeError("Initial state is_on must be a boolean (bool).")
        self._is_on: bool = is_on
        self._switches: int = 0

    def toggle(self) -> bool:
        """Toggle the switch state, increment switch count, and return new state."""
        self._is_on = not self._is_on
        self._switches += 1
        return self._is_on

    def is_on(self) -> bool:
        """Return True if the switch is on."""
        return self._is_on

    def switches(self) -> int:
        """Return the number of times the switch was toggled."""
        return self._switches