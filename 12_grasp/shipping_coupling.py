from typing import Protocol


class HasCityName(Protocol):
    """Minimal structural contract for any object exposing city_name()."""

    def city_name(self) -> str:
        """Return destination city name."""


class City:
    """City value holder."""

    def __init__(self, name: str) -> None:
        """Initialize City with non-empty name."""
        if not name or not name.strip():
            raise ValueError("City name must be non-empty.")
        self._name = name.strip()

    def name(self) -> str:
        """Return city name."""
        return self._name


class Address:
    """Address holding a City."""

    def __init__(self, city: City, street: str) -> None:
        """Initialize Address with City and street."""
        if not street or not street.strip():
            raise ValueError("Street must be non-empty.")
        self._city = city
        self._street = street.strip()

    def city_name(self) -> str:
        """Return city name from internal Address."""
        return self._city.name()


class Customer:
    """Customer exposing city_name() to keep external collaborators decoupled.

    Delegates city lookup internally so Shipping does not traverse Address or City.
    """

    def __init__(self, name: str, address: Address) -> None:
        """Initialize Customer with name and Address."""
        if not name or not name.strip():
            raise ValueError("Customer name must be non-empty.")
        self.name = name.strip()
        self._address = address

    def city_name(self) -> str:
        """Return customer's destination city name."""
        return self._address.city_name()


class Shipping:
    """Low Coupling shipping calculator depending only on city_name().

    Avoids coupling to Address or City internals by requiring only city_name().
    """

    def __init__(self, local_city: str = "Kyiv", local_rate: float = 50.0, remote_rate: float = 120.0) -> None:
        """Configure shipping rates for local vs non-local cities."""
        self._local_city = local_city.strip().lower()
        self._local_rate = float(local_rate)
        self._remote_rate = float(remote_rate)

    def cost(self, destination: HasCityName) -> float:
        """Calculate shipping cost for any object providing city_name()."""
        city = destination.city_name().strip().lower()
        if not city:
            raise ValueError("Destination city cannot be empty.")
        return self._local_rate if city == self._local_city else self._remote_rate