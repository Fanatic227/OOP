class Matrix:
    """2D numeric matrix with addition, scalar/matrix multiplication, indexing, and equality."""

    def __init__(self, rows: list[list[float]]) -> None:
        """Initialize a non-empty rectangular matrix."""
        if not isinstance(rows, list) or not rows or any(not isinstance(r, list) or not r for r in rows):
            raise ValueError("Matrix must be a non-empty list of non-empty rows.")
        cols = len(rows[0])
        if any(len(r) != cols for r in rows):
            raise ValueError("All rows must have equal length.")
        self._rows: list[list[float]] = []
        for r in rows:
            if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in r):
                raise ValueError("Matrix elements must be numbers.")
            self._rows.append([float(v) for v in r])

    @property
    def shape(self) -> tuple[int, int]:
        """Return (rows, cols)."""
        return len(self._rows), len(self._rows[0])

    def __getitem__(self, idx: tuple[int, int]) -> float:
        """Return element at m[i, j]."""
        if not isinstance(idx, tuple) or len(idx) != 2:
            raise ValueError("Index must be a (row, col) tuple.")
        r, c = idx
        if isinstance(r, bool) or isinstance(c, bool) or not isinstance(r, int) or not isinstance(c, int):
            raise ValueError("Indices must be integers.")
        return self._rows[r][c]

    def __str__(self) -> str:
        """Format rows as text."""
        return "\n".join(str(r) for r in self._rows)

    def __repr__(self) -> str:
        """Return constructor representation."""
        return f"Matrix({self._rows!r})"

    def __eq__(self, other: object) -> bool:
        """Check matrix equality."""
        return self._rows == other._rows if isinstance(other, Matrix) else NotImplemented

    def __add__(self, other: object) -> "Matrix":
        """Return sum of two same-shaped matrices."""
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError("Matrix shapes must match.")
        r_cnt, c_cnt = self.shape
        return Matrix([[self._rows[i][j] + other._rows[i][j] for j in range(c_cnt)] for i in range(r_cnt)])

    def __mul__(self, other: object) -> "Matrix":
        """Multiply by scalar or compatible Matrix."""
        if not isinstance(other, bool) and isinstance(other, (int, float)):
            f = float(other)
            return Matrix([[v * f for v in r] for r in self._rows])
        if isinstance(other, Matrix):
            r1, c1 = self.shape
            r2, c2 = other.shape
            if c1 != r2:
                raise ValueError("Incompatible matrix sizes.")
            return Matrix([[sum(self._rows[i][k] * other._rows[k][j] for k in range(c1)) for j in range(c2)] for i in range(r1)])
        return NotImplemented

    def __rmul__(self, scalar: object) -> "Matrix":
        """Multiply by scalar on the left."""
        return self.__mul__(scalar) if not isinstance(scalar, bool) and isinstance(scalar, (int, float)) else NotImplemented