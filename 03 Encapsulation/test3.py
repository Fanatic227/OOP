import math
import pytest

from bank_account import BankAccount
from circle import Circle
from email_address import Email
from inventory import Inventory
from password import Password
from person_prop import Person
from rectangle import Rectangle
from student import Student
from temperature_prop import Temperature
from thermostat import Thermostat


# --- Task 3.1: BankAccount ---


def test_bank_account_normal_operations_and_history_copy() -> None:
    """Verify deposits, withdrawals, read-only balance, and copied history."""
    acc = BankAccount("Olena", 500.0)
    acc.deposit(250.0)
    acc.withdraw(150.0)

    assert acc.owner == "Olena"
    assert acc.balance == pytest.approx(600.0)

    hist = acc.history()
    assert len(hist) == 3
    hist.clear()
    assert len(acc.history()) == 3

    with pytest.raises(AttributeError):
        acc.balance = 999999.0  # type: ignore[misc]


def test_bank_account_boundary_zero_and_exact_withdraw() -> None:
    """Verify zero initial balance and withdrawing the entire balance down to 0."""
    acc = BankAccount("Marko")
    assert acc.balance == 0.0
    assert acc.history() == []

    acc.deposit(100.0)
    acc.withdraw(100.0)
    assert acc.balance == 0.0


def test_bank_account_invalid_inputs() -> None:
    """Verify errors for overdraft, non-positive amounts, and invalid owner/balance."""
    acc = BankAccount("Iryna", 50.0)

    with pytest.raises(ValueError):
        acc.withdraw(50.01)

    with pytest.raises(ValueError):
        acc.deposit(0)

    with pytest.raises(ValueError):
        acc.withdraw(-10)

    with pytest.raises(ValueError):
        BankAccount("", 100.0)

    with pytest.raises(ValueError):
        BankAccount("Oleh", -1.0)


# --- Task 3.2: Temperature ---


def test_temperature_normal_celsius_and_fahrenheit() -> None:
    """Verify celsius setter, fahrenheit getter/setter, and conversions."""
    temp = Temperature(20.0)
    assert temp.celsius == pytest.approx(20.0)
    assert temp.fahrenheit == pytest.approx(68.0)

    temp.fahrenheit = 86.0
    assert temp.celsius == pytest.approx(30.0)
    assert temp.fahrenheit == pytest.approx(86.0)


def test_temperature_boundary_absolute_zero() -> None:
    """Verify exact absolute zero boundary (-273.15 C / -459.67 F)."""
    temp = Temperature(-273.15)
    assert temp.celsius == pytest.approx(-273.15)

    temp.celsius = 0.0
    temp.fahrenheit = -459.67
    assert temp.celsius == pytest.approx(-273.15)


def test_temperature_invalid_inputs() -> None:
    """Verify ValueError when setting below absolute zero or passing non-numbers."""
    temp = Temperature(10.0)

    with pytest.raises(ValueError):
        temp.celsius = -273.16

    with pytest.raises(ValueError):
        temp.fahrenheit = -500.0

    with pytest.raises(ValueError):
        temp.celsius = True  # type: ignore[assignment]


# --- Task 3.3: Person ---


def test_person_normal_name_trimming_and_is_adult() -> None:
    """Verify name stripping, age updates, and read-only is_adult property."""
    person = Person("  Ivan Koval  ", 25)
    assert person.name == "Ivan Koval"
    assert person.age == 25
    assert person.is_adult is True

    person.age = 17
    assert person.is_adult is False

    with pytest.raises(AttributeError):
        person.is_adult = True  # type: ignore[misc]


def test_person_boundary_ages_and_adult_threshold() -> None:
    """Verify boundary ages 0, 18, and 150."""
    p_infant = Person("Baby", 0)
    assert p_infant.age == 0
    assert p_infant.is_adult is False

    p_adult = Person("Adult", 18)
    assert p_adult.is_adult is True

    p_max = Person("Elder", 150)
    assert p_max.age == 150
    assert p_max.is_adult is True


def test_person_invalid_inputs() -> None:
    """Verify ValueError for blank names and out-of-range or invalid ages."""
    with pytest.raises(ValueError):
        Person("   ", 20)

    p = Person("Valid Name", 30)
    with pytest.raises(ValueError):
        p.name = ""

    with pytest.raises(ValueError):
        p.age = -1

    with pytest.raises(ValueError):
        p.age = 151


# --- Task 3.4: Password ---


def test_password_normal_set_and_check() -> None:
    """Verify password verification, reset via set(), and no plain-text exposure."""
    pwd = Password("SecretPass123")
    assert pwd.check("SecretPass123") is True
    assert pwd.check("WrongPass123") is False
    assert not hasattr(pwd, "password")

    pwd.set("NewStrongPass456")
    assert pwd.check("SecretPass123") is False
    assert pwd.check("NewStrongPass456") is True


def test_password_boundary_min_length_eight() -> None:
    """Verify exact minimum password length of 8 characters."""
    pwd = Password("12345678")
    assert pwd.check("12345678") is True
    assert pwd.check("1234567") is False


def test_password_invalid_inputs() -> None:
    """Verify ValueError for passwords shorter than 8 characters or non-strings."""
    with pytest.raises(ValueError):
        Password("short7")

    pwd = Password("ValidPassword1")
    with pytest.raises(ValueError):
        pwd.set("123")

    with pytest.raises(ValueError):
        pwd.set(12345678)  # type: ignore[arg-type]


# --- Task 3.5: Rectangle ---


def test_rectangle_normal_area_and_perimeter() -> None:
    """Verify width/height updates and computed area and perimeter."""
    rect = Rectangle(4.0, 5.0)
    assert rect.area == pytest.approx(20.0)
    assert rect.perimeter == pytest.approx(18.0)

    rect.width = 10.0
    assert rect.area == pytest.approx(50.0)
    assert rect.perimeter == pytest.approx(30.0)


def test_rectangle_boundary_small_positive_values() -> None:
    """Verify small positive float dimensions."""
    rect = Rectangle(0.5, 0.25)
    assert rect.area == pytest.approx(0.125)
    assert rect.perimeter == pytest.approx(1.5)


def test_rectangle_invalid_inputs() -> None:
    """Verify ValueError for zero or negative width and height."""
    with pytest.raises(ValueError):
        Rectangle(0, 5.0)

    with pytest.raises(ValueError):
        Rectangle(5.0, -2.0)

    rect = Rectangle(3.0, 4.0)
    with pytest.raises(ValueError):
        rect.width = 0.0

    with pytest.raises(ValueError):
        rect.height = -1.0


# --- Task 3.6: Thermostat ---


def test_thermostat_normal_target_and_heating_needed() -> None:
    """Verify target temperature within bounds and heating_needed() behavior."""
    therm = Thermostat(target=22.0, min_t=10.0, max_t=30.0)
    assert therm.target == pytest.approx(22.0)
    assert therm.heating_needed(19.0) is True
    assert therm.heating_needed(22.0) is False
    assert therm.heating_needed(25.0) is False


def test_thermostat_boundary_clamping_instead_of_error() -> None:
    """Verify setter clamps out-of-range values to [min_t, max_t] without raising."""
    therm = Thermostat(target=20.0, min_t=15.0, max_t=25.0)

    therm.target = 5.0
    assert therm.target == pytest.approx(15.0)

    therm.target = 40.0
    assert therm.target == pytest.approx(25.0)

    therm.target = 15.0
    assert therm.target == pytest.approx(15.0)


def test_thermostat_invalid_inputs() -> None:
    """Verify ValueError for inverted bounds or non-numeric temperatures."""
    with pytest.raises(ValueError):
        Thermostat(target=20.0, min_t=30.0, max_t=10.0)

    therm = Thermostat(target=20.0)
    with pytest.raises(ValueError):
        therm.target = "warm"  # type: ignore[assignment]

    with pytest.raises(ValueError):
        therm.heating_needed("cold")  # type: ignore[arg-type]


# --- Task 3.7: Inventory ---


def test_inventory_normal_add_remove_and_items_copy() -> None:
    """Verify adding, removing, quantity lookup, and copied items() dict."""
    inv = Inventory({"apples": 10})
    inv.add("apples", 5)
    inv.add("bananas", 3)
    inv.remove("apples", 4)

    assert inv.quantity("apples") == 11
    assert inv.quantity("bananas") == 3

    snapshot = inv.items()
    assert snapshot == {"apples": 11, "bananas": 3}
    snapshot["apples"] = 999999
    assert inv.quantity("apples") == 11


def test_inventory_boundary_empty_and_remove_all() -> None:
    """Verify absent item returns 0 and removing full stock leaves 0."""
    inv = Inventory()
    assert inv.quantity("missing") == 0
    assert inv.items() == {}

    inv.add("water", 6)
    assert inv.remove("water", 6) == 0
    assert inv.quantity("water") == 0


def test_inventory_invalid_inputs() -> None:
    """Verify ValueError when removing more than available or using invalid args."""
    inv = Inventory({"milk": 2})

    with pytest.raises(ValueError):
        inv.remove("milk", 3)

    with pytest.raises(ValueError):
        inv.add("milk", 0)

    with pytest.raises(ValueError):
        inv.add("", 5)


# --- Task 3.8: Student ---


def test_student_normal_id_name_and_grades_tuple() -> None:
    """Verify immutable id, editable name, and grades returned as tuple."""
    student = Student(101, "Sofia")
    assert student.id == 101
    assert student.name == "Sofia"
    assert student.grades == ()

    student.add_grade(90)
    student.add_grade(95.5)
    assert student.grades == (90.0, 95.5)
    assert isinstance(student.grades, tuple)

    student.name = "Sofia K."
    assert student.name == "Sofia K."

    with pytest.raises(AttributeError):
        student.id = 202  # type: ignore[misc]


def test_student_boundary_grade_limits() -> None:
    """Verify boundary grades 0 and 100."""
    student = Student("S-01", "Danylo")
    student.add_grade(0)
    student.add_grade(100)
    assert student.grades == (0.0, 100.0)


def test_student_invalid_inputs() -> None:
    """Verify ValueError for out-of-range grades or empty name."""
    student = Student(1, "Anna")

    with pytest.raises(ValueError):
        student.add_grade(-0.1)

    with pytest.raises(ValueError):
        student.add_grade(100.1)

    with pytest.raises(ValueError):
        student.name = "   "


# --- Task 3.9: Circle ---


def test_circle_normal_caching_and_invalidation() -> None:
    """Verify area is cached on repeated reads and recomputed only after radius changes."""
    circle = Circle(3.0)
    assert circle.compute_count == 0

    first_area = circle.area
    assert first_area == pytest.approx(math.pi * 9.0)
    assert circle.compute_count == 1

    second_area = circle.area
    assert second_area == pytest.approx(first_area)
    assert circle.compute_count == 1

    circle.radius = 4.0
    assert circle.compute_count == 1
    assert circle.area == pytest.approx(math.pi * 16.0)
    assert circle.compute_count == 2


def test_circle_boundary_small_radius() -> None:
    """Verify small positive radius calculation and cache behavior."""
    circle = Circle(0.1)
    assert circle.area == pytest.approx(math.pi * 0.01)
    assert circle.compute_count == 1


def test_circle_invalid_inputs() -> None:
    """Verify ValueError for zero or negative radius in __init__ and setter."""
    with pytest.raises(ValueError):
        Circle(0)

    with pytest.raises(ValueError):
        Circle(-5.0)

    circle = Circle(2.0)
    with pytest.raises(ValueError):
        circle.radius = 0.0

    with pytest.raises(ValueError):
        circle.radius = -1.0


# --- Task 3.10: Email ---


def test_email_normal_user_domain_and_update() -> None:
    """Verify valid email parsing into read-only user and domain properties."""
    email = Email("student.name@university.edu.ua")
    assert email.address == "student.name@university.edu.ua"
    assert email.user == "student.name"
    assert email.domain == "university.edu.ua"

    email.address = "admin@example.com"
    assert email.user == "admin"
    assert email.domain == "example.com"

    with pytest.raises(AttributeError):
        email.user = "hacker"  # type: ignore[misc]

    with pytest.raises(AttributeError):
        email.domain = "evil.com"  # type: ignore[misc]


def test_email_boundary_whitespace_and_minimal_valid() -> None:
    """Verify trimming outer spaces and minimal valid domain with dot."""
    email = Email("  a@b.c  ")
    assert email.address == "a@b.c"
    assert email.user == "a"
    assert email.domain == "b.c"


def test_email_invalid_inputs() -> None:
    """Verify ValueError for missing/multiple '@', missing parts, or missing dot in domain."""
    invalid_addresses = [
        "plainaddress",
        "two@@example.com",
        "@example.com",
        "user@",
        "user@localhost",
        "user@.example.com",
        "user@example.com.",
        "",
    ]

    for bad_addr in invalid_addresses:
        with pytest.raises(ValueError):
            Email(bad_addr)