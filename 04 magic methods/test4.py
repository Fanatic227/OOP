import math
import pytest

from bag_obj import Bag
from complex_num import Complex
from fraction_num import Fraction
from matrix_obj import Matrix
from money_obj import Money
from playlist import Playlist
from polynomial import Polynomial
from time_obj import Time
from vector2d import Vector
from version_obj import Version


# --- Task 4.1: Vector ---


def test_vector_normal_ops_and_immutability() -> None:
    """Verify +, -, left/right *, unary -, abs(), ==, and dot() without mutating operands."""
    v1 = Vector(3, 4)
    v2 = Vector(1, 2)

    assert v1 + v2 == Vector(4, 6)
    assert v1 - v2 == Vector(2, 2)
    assert v1 * 2 == Vector(6, 8)
    assert 0.5 * v1 == Vector(1.5, 2.0)
    assert -v1 == Vector(-3, -4)
    assert abs(v1) == pytest.approx(5.0)
    assert v1.dot(v2) == pytest.approx(11.0)
    assert v1 == Vector(3, 4) and v2 == Vector(1, 2)
    assert str(v1) == "(3.0, 4.0)" and "Vector(" in repr(v1)


def test_vector_boundary_zero_vector() -> None:
    """Verify zero vector operations and norm."""
    zero = Vector(0, 0)
    v = Vector(2, -3)

    assert abs(zero) == pytest.approx(0.0)
    assert zero + v == v
    assert 0 * v == zero
    assert zero.dot(v) == pytest.approx(0.0)


def test_vector_invalid_inputs_and_incompatible_types() -> None:
    """Verify ValueError on invalid init and TypeError on incompatible operands."""
    with pytest.raises(ValueError):
        Vector("x", 1)  # type: ignore[arg-type]

    with pytest.raises(ValueError):
        Vector(True, 1)  # type: ignore[arg-type]

    v = Vector(1, 2)
    with pytest.raises(TypeError):
        _ = v + "bad"  # type: ignore[operator]

    with pytest.raises(TypeError):
        _ = v * "bad"  # type: ignore[operator]


# --- Task 4.2: Fraction ---


def test_fraction_normal_reduction_arithmetic_and_ordering() -> None:
    """Verify auto-reduction, +, -, *, /, ordering, and float()."""
    f1 = Fraction(2, 4)
    f2 = Fraction(1, 3)

    assert str(f1) == "1/2"
    assert f1 + f2 == Fraction(5, 6)
    assert f1 - f2 == Fraction(1, 6)
    assert f1 * f2 == Fraction(1, 6)
    assert f1 / f2 == Fraction(3, 2)
    assert f2 < f1 <= Fraction(1, 2)
    assert f1 > f2 >= Fraction(1, 3)
    assert float(f1) == pytest.approx(0.5)
    assert "Fraction(" in repr(f1)


def test_fraction_boundary_negative_denominator_and_whole() -> None:
    """Verify sign normalization and whole-number formatting."""
    f = Fraction(6, -3)
    assert str(f) == "-2"
    assert float(f) == pytest.approx(-2.0)

    z = Fraction(0, 5)
    assert str(z) == "0"
    assert z < Fraction(1, 10)


def test_fraction_invalid_inputs() -> None:
    """Verify ValueError for zero denominator, division by zero, and bad types."""
    with pytest.raises(ValueError):
        Fraction(1, 0)

    with pytest.raises(ValueError):
        Fraction(1.5, 2)  # type: ignore[arg-type]

    with pytest.raises(ValueError):
        _ = Fraction(1, 2) / Fraction(0, 1)

    with pytest.raises(TypeError):
        _ = Fraction(1, 2) + 1  # type: ignore[operator]


# --- Task 4.3: Time ---


def test_time_normal_normalization_ops_comparisons_and_hash() -> None:
    """Verify normalization, +, -, comparisons, str format, and set/dict hashing."""
    t1 = Time(1, 45, 30)
    t2 = Time(0, 30, 45)

    assert str(t1) == "01:45:30"
    assert t1 + t2 == Time(2, 16, 15)
    assert t1 - t2 == Time(1, 14, 45)
    assert t2 < t1
    assert t1 > t2
    assert len({t1, Time(1, 45, 30), t2}) == 2
    assert "Time(" in repr(t1)


def test_time_boundary_overflow_and_zero_difference() -> None:
    """Verify 24-hour wrap-around and subtracting identical times to 00:00:00."""
    wrapped = Time(23, 59, 59) + Time(0, 0, 2)
    assert str(wrapped) == "00:00:01"

    t = Time(5, 10, 20)
    assert str(t - t) == "00:00:00"
    assert Time(0, 0, 0) <= t


def test_time_invalid_inputs() -> None:
    """Verify ValueError for negative components or subtraction below 00:00:00."""
    with pytest.raises(ValueError):
        Time(-1, 0, 0)

    with pytest.raises(ValueError):
        _ = Time(1, 0, 0) - Time(2, 0, 0)

    with pytest.raises(TypeError):
        _ = Time(1, 0, 0) + 10  # type: ignore[operator]


# --- Task 4.4: Matrix ---


def test_matrix_normal_ops_indexing_equality_and_str() -> None:
    """Verify +, scalar/matrix *, m[i, j], ==, and str without mutation."""
    m1 = Matrix([[1, 2], [3, 4]])
    m2 = Matrix([[5, 6], [7, 8]])

    assert m1[0, 1] == pytest.approx(2.0)
    assert m1 + m2 == Matrix([[6, 8], [10, 12]])
    assert m1 * 2 == Matrix([[2, 4], [6, 8]])
    assert 2 * m1 == Matrix([[2, 4], [6, 8]])
    assert m1 * m2 == Matrix([[19, 22], [43, 50]])
    assert m1 == Matrix([[1, 2], [3, 4]])
    assert "[1.0, 2.0]" in str(m1)
    assert "Matrix(" in repr(m1)


def test_matrix_boundary_non_square_multiplication() -> None:
    """Verify multiplication of 2x3 and 3x2 matrices."""
    a = Matrix([[1, 2, 3], [0, 1, 4]])
    b = Matrix([[2, 0], [1, 3], [1, 1]])
    assert a * b == Matrix([[7, 9], [5, 7]])


def test_matrix_invalid_shapes_and_inputs() -> None:
    """Verify ValueError on jagged rows or mismatched dimensions."""
    with pytest.raises(ValueError):
        Matrix([[1, 2], [3]])

    m2x2 = Matrix([[1, 2], [3, 4]])
    m3x2 = Matrix([[1, 2], [3, 4], [5, 6]])

    with pytest.raises(ValueError):
        _ = m2x2 + m3x2

    with pytest.raises(ValueError):
        _ = m2x2 * m3x2

    with pytest.raises(TypeError):
        _ = m2x2 + "invalid"  # type: ignore[operator]


# --- Task 4.5: Complex ---


def test_complex_normal_ops_with_reals_abs_and_conjugate() -> None:
    """Verify +, -, *, real-number ops on both sides, abs(), conjugate(), and ==."""
    c1 = Complex(3, 4)
    c2 = Complex(1, -2)

    assert c1 + c2 == Complex(4, 2)
    assert c1 - c2 == Complex(2, 6)
    assert c1 * c2 == Complex(11, -2)
    assert c1 + 2 == Complex(5, 4)
    assert 2 + c1 == Complex(5, 4)
    assert 10 - c1 == Complex(7, -4)
    assert 2 * c1 == Complex(6, 8)
    assert abs(c1) == pytest.approx(5.0)
    assert c1.conjugate() == Complex(3, -4)
    assert str(c1) == "3.0 + 4.0i"
    assert "Complex(" in repr(c1)


def test_complex_boundary_pure_real_equality() -> None:
    """Verify equality between real-valued Complex and plain real numbers."""
    real_c = Complex(5, 0)
    assert real_c == 5
    assert 5 == real_c
    assert abs(Complex(0, 0)) == pytest.approx(0.0)


def test_complex_invalid_inputs() -> None:
    """Verify ValueError on non-numeric init and TypeError on incompatible operands."""
    with pytest.raises(ValueError):
        Complex("a", 1)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        _ = Complex(1, 2) + "bad"  # type: ignore[operator]

    with pytest.raises(TypeError):
        _ = "bad" + Complex(1, 2)  # type: ignore[operator]


# --- Task 4.6: Polynomial ---


def test_polynomial_normal_call_str_degree_add_and_mul() -> None:
    """Verify evaluation, formatting, degree, addition, and multiplication."""
    p = Polynomial([1, 0, 2])
    assert p.degree == 2
    assert str(p) == "1 + 2x^2"
    assert p(3) == pytest.approx(19.0)

    q = Polynomial([2, 3])
    assert p + q == Polynomial([3, 3, 2])
    assert q * q == Polynomial([4, 12, 9])
    assert "Polynomial(" in repr(p)


def test_polynomial_boundary_constant_and_trailing_zeros() -> None:
    """Verify trailing zero trimming and constant zero polynomial."""
    p = Polynomial([5, 0, 0])
    assert p.degree == 0
    assert str(p) == "5"
    assert p(100) == pytest.approx(5.0)

    zero_p = Polynomial([0, 0])
    assert str(zero_p) == "0"
    assert zero_p(10) == pytest.approx(0.0)


def test_polynomial_invalid_inputs() -> None:
    """Verify ValueError on empty/invalid coefficients or non-numeric x."""
    with pytest.raises(ValueError):
        Polynomial([])

    with pytest.raises(ValueError):
        Polynomial([1, "x"])  # type: ignore[list-item]

    p = Polynomial([1, 2])
    with pytest.raises(ValueError):
        p("bad")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        _ = p + 5  # type: ignore[operator]


# --- Task 4.7: Playlist ---


def test_playlist_normal_container_ops_add_and_iadd() -> None:
    """Verify len, indexing, slicing, in, iter, bool, +, and +=."""
    pl1 = Playlist(["Song A", "Song B", "Song C"])
    pl2 = Playlist(["Song D"])

    assert len(pl1) == 3
    assert bool(pl1) is True
    assert pl1[1] == "Song B"
    assert pl1[:2] == ["Song A", "Song B"]
    assert "Song C" in pl1
    assert "Missing" not in pl1
    assert list(pl1) == ["Song A", "Song B", "Song C"]

    merged = pl1 + pl2
    assert len(merged) == 4
    assert len(pl1) == 3

    pl1 += "Song E"
    assert len(pl1) == 4
    assert "Song E" in pl1
    assert "Playlist(" in repr(pl1) and "tracks)" in str(pl1)


def test_playlist_boundary_empty_playlist() -> None:
    """Verify empty playlist falsiness, length 0, and membership."""
    empty = Playlist()
    assert len(empty) == 0
    assert bool(empty) is False
    assert "Any" not in empty


def test_playlist_invalid_inputs() -> None:
    """Verify ValueError on blank track titles or bad index types."""
    with pytest.raises(ValueError):
        Playlist(["Good", "   "])

    pl = Playlist(["Track 1"])
    with pytest.raises(ValueError):
        _ = pl["0"]  # type: ignore[index]

    with pytest.raises(TypeError):
        _ = pl + ["Track 2"]  # type: ignore[operator]


# --- Task 4.8: Version ---


def test_version_normal_numeric_comparison_and_sorting() -> None:
    """Verify 1.2.10 > 1.2.9, equality, hashing, str, and sorted()."""
    v_old = Version("1.2.9")
    v_new = Version("1.2.10")
    v_major = Version("2.0.0")

    assert v_new > v_old
    assert v_old < v_new < v_major
    assert v_new == Version("1.2.10")
    assert str(v_new) == "1.2.10"
    assert "Version(" in repr(v_new)

    unsorted = [v_major, v_new, v_old]
    assert sorted(unsorted) == [v_old, v_new, v_major]


def test_version_boundary_trailing_zeros_and_set_dedup() -> None:
    """Verify trailing zeros equivalence in equality and set/dict hash."""
    v1 = Version("1.0")
    v2 = Version("1.0.0")

    assert v1 == v2
    assert hash(v1) == hash(v2)
    assert len({v1, v2}) == 1


def test_version_invalid_inputs() -> None:
    """Verify ValueError for malformed version strings."""
    for bad in ("", "1.2.a", ".1.2", "1.2.", "-1.0"):
        with pytest.raises(ValueError):
            Version(bad)

    with pytest.raises(TypeError):
        _ = Version("1.0") < "1.0"  # type: ignore[operator]


# --- Task 4.9: Money ---


def test_money_normal_ops_comparisons_bool_and_sum() -> None:
    """Verify +, -, *, comparisons, bool(), str(), and sum() with __radd__."""
    m1 = Money(1550, "UAH")
    m2 = Money(450, "UAH")

    assert str(m1) == "15.50 UAH"
    assert bool(m1) is True
    assert m1 + m2 == Money(2000, "UAH")
    assert m1 - m2 == Money(1100, "UAH")
    assert m2 * 3 == Money(1350, "UAH")
    assert 2 * m2 == Money(900, "UAH")
    assert m2 < m1 and m1 > m2 and m1 >= Money(1550, "UAH")
    assert sum([m1, m2, Money(500, "UAH")]) == Money(2500, "UAH")
    assert "Money(" in repr(m1)


def test_money_boundary_zero_and_negative_amount() -> None:
    """Verify zero falsiness and negative balance formatting."""
    zero = Money(0, "USD")
    assert bool(zero) is False
    assert str(zero) == "0.00 USD"

    neg = Money(-205, "EUR")
    assert str(neg) == "-2.05 EUR"


def test_money_currency_mismatch_and_invalid_inputs() -> None:
    """Verify ValueError on currency mismatch or invalid constructor args."""
    uah = Money(100, "UAH")
    usd = Money(100, "USD")

    with pytest.raises(ValueError):
        _ = uah + usd

    with pytest.raises(ValueError):
        _ = uah - usd

    with pytest.raises(ValueError):
        _ = uah < usd

    with pytest.raises(ValueError):
        Money(12.5, "UAH")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        _ = uah + 100  # type: ignore[operator]


# --- Task 4.10: Bag ---


def test_bag_normal_indexing_len_in_add_eq_and_iter() -> None:
    """Verify bag[k], bag[k] = n, len, in, +, ==, and iteration with duplicates."""
    bag = Bag(["a", "b", "a"])
    assert bag["a"] == 2
    assert bag["b"] == 1
    assert bag["missing"] == 0
    assert len(bag) == 3
    assert "a" in bag and "z" not in bag
    assert sorted(bag) == ["a", "a", "b"]

    bag["c"] = 2
    assert len(bag) == 5

    other = Bag(["a", "d"])
    merged = bag + other
    assert merged["a"] == 3
    assert merged["d"] == 1
    assert bag["a"] == 2
    assert merged == Bag(["a", "a", "a", "b", "c", "c", "d"])
    assert "Bag(" in repr(bag) and str(bag).startswith("Bag(")


def test_bag_boundary_setting_zero_removes_element() -> None:
    """Verify setting multiplicity to 0 removes item and reduces len."""
    bag = Bag(["x", "x", "y"])
    bag["x"] = 0

    assert bag["x"] == 0
    assert "x" not in bag
    assert len(bag) == 1
    assert list(bag) == ["y"]


def test_bag_invalid_inputs() -> None:
    """Verify ValueError for negative counts or unhashable elements."""
    bag = Bag()

    with pytest.raises(ValueError):
        bag["a"] = -1

    with pytest.raises(ValueError):
        Bag(["ok", ["unhashable"]])

    with pytest.raises(TypeError):
        _ = bag + {"a": 1}  # type: ignore[operator]