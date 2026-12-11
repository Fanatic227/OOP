# Responsibility -> Class -> GRASP Principle table:
# - Store seats & base price, validate seat existence -> Session -> Information Expert
# - Compute seat price by tariff (Standard / VIP) -> PriceRule (Standard, Vip) -> Polymorphism & Protected Variations
# - Hold reserved seat & price -> Booking -> Information Expert / Creator
# - Persist and query bookings -> BookingRepository -> Pure Fabrication
# - Receive booking requests & return {"ok": ..., ...} -> BookingController -> Controller

from abc import ABC, abstractmethod


class CinemaError(Exception):
    """Base error for cinema seat booking issues."""


class SeatNotFoundError(CinemaError):
    """Raised when requested seat does not exist in the session."""


class SeatTakenError(CinemaError):
    """Raised when requested seat is already booked."""


class PriceRule(ABC):
    """Polymorphism and Protected Variations interface for seat pricing rules.

    Allows adding pricing rules without changing Session or BookingController.
    """

    @abstractmethod
    def price_for(self, base_price: float) -> float:
        """Compute final price from session base price."""


class StandardRule(PriceRule):
    """Standard ticket pricing rule (100% of base price)."""

    def price_for(self, base_price: float) -> float:
        """Return unchanged base price."""
        return round(base_price, 2)


class VipRule(PriceRule):
    """VIP ticket pricing rule (150% of base price)."""

    def price_for(self, base_price: float) -> float:
        """Return 150% of base price."""
        return round(base_price * 1.5, 2)


class Booking:
    """Information Expert for a single seat reservation and its charged price.

    Encapsulates seat label and agreed price for the reservation.
    """

    def __init__(self, seat: str, price: float) -> None:
        """Create a Booking for seat at given price."""
        self.seat = seat
        self.price = float(price)


class Session:
    """Information Expert for session seats, availability, and base ticket price.

    Owns seat inventory and validates seat existence and availability directly.
    """

    def __init__(self, seats: set[str], base_price: float) -> None:
        """Initialize Session with available seat labels and non-negative base price."""
        if base_price < 0:
            raise ValueError("Base price cannot be negative.")
        self._all_seats: set[str] = {s.strip().upper() for s in seats if s.strip()}
        self._taken_seats: set[str] = set()
        self._base_price = float(base_price)

    def reserve(self, seat: str, rule: PriceRule) -> Booking:
        """Reserve seat using PriceRule or raise SeatNotFoundError / SeatTakenError."""
        code = seat.strip().upper() if isinstance(seat, str) else ""
        if code not in self._all_seats:
            raise SeatNotFoundError(f"Seat {code!r} does not exist.")
        if code in self._taken_seats:
            raise SeatTakenError(f"Seat {code!r} is already taken.")
        self._taken_seats.add(code)
        return Booking(seat=code, price=rule.price_for(self._base_price))


class BookingRepository:
    """Pure Fabrication storing confirmed bookings for a session.

    Separates booking storage from Session and BookingController.
    """

    def __init__(self) -> None:
        """Initialize empty booking store."""
        self._bookings: dict[str, Booking] = {}

    def save(self, booking: Booking) -> None:
        """Persist booking by seat code."""
        self._bookings[booking.seat] = booking

    def get(self, seat: str) -> Booking | None:
        """Return booking for seat or None."""
        return self._bookings.get(seat.strip().upper())

    def count(self) -> int:
        """Return total number of saved bookings."""
        return len(self._bookings)


class BookingController:
    """Controller handling seat booking requests and formatting status dictionaries.

    Coordinates Session and BookingRepository and converts domain errors into responses.
    """

    def __init__(self, session: Session, repo: BookingRepository) -> None:
        """Initialize controller with Session and BookingRepository."""
        self._session = session
        self._repo = repo

    def book(self, seat: str, rule: PriceRule) -> dict[str, object]:
        """Attempt to book seat; return {'ok': True, ...} or {'ok': False, 'error': ...}."""
        try:
            booking = self._session.reserve(seat, rule)
            self._repo.save(booking)
            return {"ok": True, "seat": booking.seat, "price": booking.price}
        except CinemaError as exc:
            return {"ok": False, "error": str(exc)}