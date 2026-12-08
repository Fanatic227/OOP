class Engine:
    """Engine part owned via composition by Car."""

    def __init__(self, power_hp: int) -> None:
        if power_hp <= 0:
            raise ValueError("Engine power must be positive.")
        self.power_hp = int(power_hp)
        self._running = False

    @property
    def running(self) -> bool:
        """Return whether the engine is currently running."""
        return self._running

    def start(self) -> None:
        """Start the engine."""
        self._running = True

    def stop(self) -> None:
        """Stop the engine."""
        self._running = False


class Car:
    """Car composed with an Engine created internally (composition)."""

    def __init__(self, power_hp: int) -> None:
        self._engine = Engine(power_hp)
        self._mileage = 0.0

    @property
    def engine_running(self) -> bool:
        """Return engine running state."""
        return self._engine.running

    @property
    def mileage(self) -> float:
        """Return driven distance in kilometers."""
        return self._mileage

    def start(self) -> None:
        """Start car engine."""
        self._engine.start()

    def stop(self) -> None:
        """Stop car engine."""
        self._engine.stop()

    def drive(self, km: float) -> float:
        """Drive km when engine is running; raise RuntimeError otherwise."""
        if km < 0:
            raise ValueError("Distance cannot be negative.")
        if not self._engine.running:
            raise RuntimeError("Cannot drive while engine is stopped.")
        self._mileage += float(km)
        return self._mileage