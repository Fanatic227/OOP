import math


class Car:
    """Car with brand, tank capacity, current fuel level, and fuel consumption per 100 km."""

    def __init__(
        self,
        brand: str,
        tank_capacity: float,
        fuel: float,
        consumption_per_100km: float,
    ) -> None:
        if not isinstance(brand, str) or not brand.strip():
            raise ValueError("Car brand cannot be empty.")
        for val, label in (
            (tank_capacity, "tank_capacity"),
            (fuel, "fuel"),
            (consumption_per_100km, "consumption_per_100km"),
        ):
            if isinstance(val, bool) or not isinstance(val, (int, float)):
                raise TypeError(f"Parameter {label} must be a number.")
            if not math.isfinite(val):
                raise ValueError(f"Parameter {label} must be a finite number.")

        if tank_capacity <= 0:
            raise ValueError("Tank capacity must be positive.")
        if consumption_per_100km <= 0:
            raise ValueError("Fuel consumption per 100 km must be positive.")
        if not (0 <= fuel <= tank_capacity):
            raise ValueError("Current fuel level must be within [0, tank_capacity].")

        self.brand = brand.strip()
        self.tank_capacity = float(tank_capacity)
        self.fuel = float(fuel)
        self.consumption_per_100km = float(consumption_per_100km)

    def refuel(self, liters: float) -> float:
        """Refuel by liters (up to tank capacity) and return current fuel level."""
        if isinstance(liters, bool) or not isinstance(liters, (int, float)):
            raise TypeError("Refuel amount must be a number.")
        if not math.isfinite(liters) or liters < 0:
            raise ValueError("Refuel amount must be non-negative.")
        self.fuel = min(self.tank_capacity, self.fuel + float(liters))
        return self.fuel

    def range_left(self) -> float:
        """Return remaining driving range in kilometers with current fuel."""
        return (self.fuel / self.consumption_per_100km) * 100.0

    def drive(self, km: float) -> float:
        """Drive up to km kilometers (limited by fuel) and return actual distance driven."""
        if isinstance(km, bool) or not isinstance(km, (int, float)):
            raise TypeError("Distance km must be a number.")
        if not math.isfinite(km) or km < 0:
            raise ValueError("Distance km must be non-negative.")

        max_km = self.range_left()
        actual_km = min(float(km), max_km)
        used_fuel = (actual_km / 100.0) * self.consumption_per_100km
        self.fuel = max(0.0, self.fuel - used_fuel)
        return actual_km