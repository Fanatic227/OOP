class Polynomial:
    """Polynomial with coefficients starting from constant term a0."""

    def __init__(self, coeffs: list[float] | tuple[float, ...]) -> None:
        """Initialize polynomial from non-empty numeric coefficients."""
        if not isinstance(coeffs, (list, tuple)) or not coeffs:
            raise ValueError("Coefficients must be a non-empty list or tuple.")
        if any(isinstance(c, bool) or not isinstance(c, (int, float)) for c in coeffs):
            raise ValueError("Coefficients must be numbers.")
        trimmed = [float(c) for c in coeffs]
        while len(trimmed) > 1 and trimmed[-1] == 0.0:
            trimmed.pop()
        self._coeffs = trimmed

    @property
    def degree(self) -> int:
        """Return polynomial degree."""
        return len(self._coeffs) - 1

    def __call__(self, x: float) -> float:
        """Evaluate polynomial at x using Horner's method."""
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise ValueError("x must be a number.")
        val, total = float(x), 0.0
        for c in reversed(self._coeffs):
            total = total * val + c
        return total

    def __str__(self) -> str:
        """Format polynomial like '1 + 2x^2'."""
        parts: list[str] = []
        for deg, raw in enumerate(self._coeffs):
            if raw == 0.0:
                continue
            num = int(raw) if raw.is_integer() else raw
            mag = abs(num)
            term = str(mag) if deg == 0 else ("x" if mag == 1 else f"{mag}x") + (f"^{deg}" if deg > 1 else "")
            if not parts:
                parts.append(f"-{term}" if num < 0 else term)
            else:
                parts.append(f"{'-' if num < 0 else '+'} {term}")
        return " ".join(parts) if parts else "0"

    def __repr__(self) -> str:
        """Return constructor representation."""
        return f"Polynomial({self._coeffs!r})"

    def __add__(self, other: object) -> "Polynomial":
        """Return new polynomial sum."""
        if not isinstance(other, Polynomial):
            return NotImplemented
        n = max(len(self._coeffs), len(other._coeffs))
        res = [
            (self._coeffs[i] if i < len(self._coeffs) else 0.0)
            + (other._coeffs[i] if i < len(other._coeffs) else 0.0)
            for i in range(n)
        ]
        return Polynomial(res)

    def __mul__(self, other: object) -> "Polynomial":
        """Return new polynomial product."""
        if not isinstance(other, Polynomial):
            return NotImplemented
        res = [0.0] * (len(self._coeffs) + len(other._coeffs) - 1)
        for i, a in enumerate(self._coeffs):
            for j, b in enumerate(other._coeffs):
                res[i + j] += a * b
        return Polynomial(res)

    def __eq__(self, other: object) -> bool:
        """Check equality of coefficients."""
        return self._coeffs == other._coeffs if isinstance(other, Polynomial) else NotImplemented