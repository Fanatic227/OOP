from functools import total_ordering
import math


@total_ordering
class Fraction:
    """Reduced rational number with arithmetic, ordering, and float conversion."""

    def __init__(self, numerator: int, denominator: int = 1) -> None:
        """Initialize and reduce a fraction with non-zero denominator."""
        if isinstance(numerator, bool) or isinstance(denominator, bool) or not isinstance(numerator, int) or not isinstance(denominator, int):
            raise ValueError("Numerator and denominator must be integers.")
        if denominator == 0:
            raise ValueError("Denominator cannot be zero.")
        if denominator < 0:
            numerator, denominator = -numerator, -denominator
        g = math.gcd(numerator, denominator)
        self._num, self._den = numerator // g, denominator // g

    def __str__(self) -> str:
        """Return string representation."""
        return str(self._num) if self._den == 1 else f"{self._num}/{self._den}"

    def __repr__(self) -> str:
        """Return constructor representation."""
        return f"Fraction({self._num!r}, {self._den!r})"

    def __add__(self, other: object) -> "Fraction":
        """Return sum of two fractions."""
        return Fraction(self._num * other._den + other._num * self._den, self._den * other._den) if isinstance(other, Fraction) else NotImplemented

    def __sub__(self, other: object) -> "Fraction":
        """Return difference of two fractions."""
        return Fraction(self._num * other._den - other._num * self._den, self._den * other._den) if isinstance(other, Fraction) else NotImplemented

    def __mul__(self, other: object) -> "Fraction":
        """Return product of two fractions."""
        return Fraction(self._num * other._num, self._den * other._den) if isinstance(other, Fraction) else NotImplemented

    def __truediv__(self, other: object) -> "Fraction":
        """Return quotient of two fractions."""
        if not isinstance(other, Fraction):
            return NotImplemented
        if other._num == 0:
            raise ValueError("Cannot divide by zero fraction.")
        return Fraction(self._num * other._den, self._den * other._num)

    def __eq__(self, other: object) -> bool:
        """Check equality of two fractions."""
        return (self._num == other._num and self._den == other._den) if isinstance(other, Fraction) else NotImplemented

    def __lt__(self, other: object) -> bool:
        """Check if self < other."""
        return (self._num * other._den < other._num * self._den) if isinstance(other, Fraction) else NotImplemented

    def __float__(self) -> float:
        """Convert fraction to float."""
        return self._num / self._den