from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract vehicle with max speed and travel time calculation."""

    @property
    @abstractmethod
    def max_speed(self) -> float:
        """Maximum speed in km/h."""

    def travel_time(self, km: float) -> float:
        """Return travel time in hours for given distance in km."""
        if km < 0:
            raise ValueError("Distance cannot be negative.")
        if km == 0:
            return 0.0
        return km / self.max_speed


class Car(Vehicle):
    """Car vehicle."""

    def __init__(self, speed: float = 120.0) -> None:
        if speed <= 0:
            raise ValueError("Speed must be positive.")
        self._speed = float(speed)

    @property
    def max_speed(self) -> float:
        """Return car max speed in km/h."""
        return self._speed


class Bicycle(Vehicle):
    """Bicycle vehicle."""

    def __init__(self, speed: float = 20.0) -> None:
        if speed <= 0:
            raise ValueError("Speed must be positive.")
        self._speed = float(speed)

    @property
    def max_speed(self) -> float:
        """Return bicycle max speed in km/h."""
        return self._speed


class Plane(Vehicle):
    """Plane vehicle."""

    def __init__(self, speed: float = 800.0) -> None:
        if speed <= 0:
            raise ValueError("Speed must be positive.")
        self._speed = float(speed)

    @property
    def max_speed(self) -> float:
        """Return plane max speed in km/h."""
        return self._speed