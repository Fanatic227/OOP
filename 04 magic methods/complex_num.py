import math


class Complex:
    """Complex number supporting real-number arithmetic, abs(), conjugate(), and ==."""

    def __init__(self, real: float = 0.0, imag: float = 0.0) -> None:
        """Initialize complex number with numeric parts."""
        if isinstance(real, bool) or isinstance(imag, bool) or not isinstance(real, (int, float)) or not isinstance(imag, (int, float)):
            raise ValueError("Real and imaginary parts must be numbers.")
        self._real, self._imag = float(real), float(imag)

    def _as_complex(other: object) -> "Complex | None":
        """Convert Complex or real number to Complex."""
        if isinstance(other, Complex):
            return other
        if not isinstance(other, bool) and isinstance(other, (int, float)):
            return Complex(float(other), 0.0)
        return None

    def __str__(self) -> str:
        """Format as a + bi / a - bi."""
        sign = "+" if self._imag >= 0 else "-"
        return f"{self._real} {sign} {abs(self._imag)}i"

    def __repr__(self) -> str:
        """Return constructor representation."""
        return f"Complex({self._real!r}, {self._imag!r})"

    def __add__(self, other: object) -> "Complex":
        """Return self + other."""
        rhs = Complex._as_complex(other)
        return Complex(self._real + rhs._real, self._imag + rhs._imag) if rhs else NotImplemented

    def __radd__(self, other: object) -> "Complex":
        """Return other + self."""
        return self.__add__(other)

    def __sub__(self, other: object) -> "Complex":
        """Return self - other."""
        rhs = Complex._as_complex(other)
        return Complex(self._real - rhs._real, self._imag - rhs._imag) if rhs else NotImplemented

    def __rsub__(self, other: object) -> "Complex":
        """Return other - self."""
        lhs = Complex._as_complex(other)
        return Complex(lhs._real - self._real, lhs._imag - self._imag) if lhs else NotImplemented

    def __mul__(self, other: object) -> "Complex":
        """Return self * other."""
        rhs = Complex._as_complex(other)
        if not rhs:
            return NotImplemented
        return Complex(
            self._real * rhs._real - self._imag * rhs._imag,
            self._real * rhs._imag + self._imag * rhs._real,
        )

    def __rmul__(self, other: object) -> "Complex":
        """Return other * self."""
        return self.__mul__(other)

    def __abs__(self) -> float:
        """Return modulus."""
        return math.hypot(self._real, self._imag)

    def conjugate(self) -> "Complex":
        """Return complex conjugate."""
        return Complex(self._real, -self._imag)

    def __eq__(self, other: object) -> bool:
        """Check equality."""
        rhs = Complex._as_complex(other)
        return (self._real == rhs._real and self._imag == rhs._imag) if rhs else NotImplemented