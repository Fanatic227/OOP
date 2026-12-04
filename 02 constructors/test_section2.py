import pytest

from config import Config
from date_class import Date
from employee import Employee
from math_utils import MathUtils
from money import Money
from person import Person
from pizza import Pizza
from registry import Registry
from temperature import Temperature
from ticket import Ticket


# --- Task 2.1: Employee ---


def test_employee_normal_and_default_salary() -> None:
    """Verify default salary, counter increment, and standard raise."""
    Employee.count = 0
    emp1 = Employee("Olena")
    emp2 = Employee("Marko", 20000)

    assert emp1.salary == 10000.0
    assert emp2.salary == 20000.0
    assert Employee.count == 2
    assert emp1.raise_salary(15) == pytest.approx(11500.0)


def test_employee_boundary_zero_values() -> None:
    """Verify boundary cases with zero salary and a zero-percent raise."""
    Employee.count = 0
    emp = Employee("Iryna", 0)

    assert emp.salary == 0.0
    assert emp.raise_salary(0) == 0.0
    assert Employee.count == 1


def test_employee_invalid_inputs() -> None:
    """Verify validation errors for invalid constructor and raise_salary inputs."""
    with pytest.raises(ValueError):
        Employee("")

    with pytest.raises(ValueError):
        Employee("Oleh", -500)

    emp = Employee("Oleh", 10000)
    with pytest.raises(ValueError):
        emp.raise_salary(-10)


# --- Task 2.2: Temperature ---


def test_temperature_normal_conversions() -> None:
    """Verify standard initialization, conversions, and classmethods."""
    temp_c = Temperature(25.0)
    temp_f = Temperature.from_fahrenheit(77.0)
    temp_k = Temperature.from_kelvin(298.15)

    assert temp_c.to_fahrenheit() == pytest.approx(77.0)
    assert temp_f.celsius == pytest.approx(25.0)
    assert temp_k.celsius == pytest.approx(25.0)
    assert Temperature.is_valid(25.0) is True


def test_temperature_boundary_absolute_zero() -> None:
    """Verify boundary behavior at absolute zero (-273.15 C / 0 K)."""
    temp_min = Temperature(-273.15)
    temp_from_k = Temperature.from_kelvin(0.0)

    assert Temperature.is_valid(-273.15) is True
    assert temp_min.celsius == pytest.approx(-273.15)
    assert temp_from_k.celsius == pytest.approx(-273.15)


def test_temperature_invalid_inputs() -> None:
    """Verify errors for below-absolute-zero values and invalid types."""
    assert Temperature.is_valid(-273.16) is False
    assert Temperature.is_valid(True) is False

    with pytest.raises(ValueError):
        Temperature(-300.0)

    with pytest.raises(ValueError):
        Temperature.from_kelvin(-1.0)


# --- Task 2.3: Date ---


def test_date_normal_and_from_string() -> None:
    """Verify standard Date construction, parsing, and days_in_month."""
    d1 = Date(2025, 4, 15)
    d2 = Date.from_string("2025-12-31")

    assert (d1.year, d1.month, d1.day) == (2025, 4, 15)
    assert (d2.year, d2.month, d2.day) == (2025, 12, 31)
    assert d1.days_in_month() == 30
    assert d2.days_in_month() == 31


def test_date_boundary_leap_and_century_years() -> None:
    """Verify leap year rules including century and 400-year boundaries."""
    assert Date.is_leap(2024) is True
    assert Date.is_leap(1900) is False
    assert Date.is_leap(2000) is True

    leap_feb = Date(2024, 2, 29)
    common_feb = Date(2023, 2, 28)
    assert leap_feb.days_in_month() == 29
    assert common_feb.days_in_month() == 28


def test_date_invalid_inputs() -> None:
    """Verify errors for invalid dates and malformed strings."""
    with pytest.raises(ValueError):
        Date(2023, 2, 29)

    with pytest.raises(ValueError):
        Date(2025, 13, 1)

    with pytest.raises(ValueError):
        Date.from_string("15-04-2025")


# --- Task 2.4: MathUtils ---


def test_math_utils_normal_operations() -> None:
    """Verify standard results for gcd, is_prime, factorial, and fibonacci."""
    assert MathUtils.gcd(48, 18) == 6
    assert MathUtils.is_prime(17) is True
    assert MathUtils.is_prime(18) is False
    assert MathUtils.factorial(5) == 120
    assert MathUtils.fibonacci(7) == 13


def test_math_utils_boundary_cases() -> None:
    """Verify boundary inputs like 0, 1, 2, and coprime/zero values in gcd."""
    assert MathUtils.gcd(0, 5) == 5
    assert MathUtils.gcd(0, 0) == 0
    assert MathUtils.is_prime(2) is True
    assert MathUtils.is_prime(1) is False
    assert MathUtils.factorial(0) == 1
    assert MathUtils.fibonacci(0) == 0
    assert MathUtils.fibonacci(1) == 1


def test_math_utils_invalid_inputs() -> None:
    """Verify errors for negative numbers or invalid types."""
    with pytest.raises(ValueError):
        MathUtils.factorial(-1)

    with pytest.raises(ValueError):
        MathUtils.fibonacci(-3)

    assert MathUtils.is_prime(-5) is False
    assert MathUtils.is_prime(0) is False


# --- Task 2.5: Config ---


def test_config_normal_and_instance_isolation() -> None:
    """Verify fallback to defaults and isolation between instances."""
    Config.defaults = {"retries": 3, "timeout": 10, "debug": False}
    cfg1 = Config({"timeout": 30})
    cfg2 = Config()

    assert cfg1.get("timeout") == 30
    assert cfg1.get("retries") == 3
    assert cfg2.get("timeout") == 10

    cfg1.set("debug", True)
    assert cfg1.get("debug") is True
    assert cfg2.get("debug") is False


def test_config_boundary_empty_and_falsy_values() -> None:
    """Verify empty config and falsy values (0, False, empty string)."""
    Config.defaults = {"limit": 100, "enabled": True, "prefix": "app"}
    cfg = Config({"limit": 0, "enabled": False, "prefix": ""})

    assert cfg.get("limit") == 0
    assert cfg.get("enabled") is False
    assert cfg.get("prefix") == ""
    assert cfg.get("missing_key") is None


def test_config_invalid_inputs() -> None:
    """Verify errors when initializing or setting invalid config data."""
    with pytest.raises(ValueError):
        Config("not_a_dict")  # type: ignore[arg-type]

    cfg = Config()
    with pytest.raises(ValueError):
        cfg.set("", "value")


# --- Task 2.6: Ticket ---


def test_ticket_normal_sequential_ids() -> None:
    """Verify auto-incrementing ticket IDs and Ticket.created() count."""
    Ticket._last_id = 0
    Ticket._count = 0

    t1 = Ticket("Concert")
    t2 = Ticket("Cinema")
    t3 = Ticket("Theater")

    assert t1.ticket_id == 1
    assert t2.ticket_id == 2
    assert t3.ticket_id == 3
    assert Ticket.created() == 3


def test_ticket_boundary_zero_created() -> None:
    """Verify created() returns 0 when no tickets have been created."""
    Ticket._last_id = 0
    Ticket._count = 0

    assert Ticket.created() == 0


def test_ticket_invalid_inputs() -> None:
    """Verify validation error for empty or non-string event/title names."""
    Ticket._last_id = 0
    Ticket._count = 0

    with pytest.raises(ValueError):
        Ticket("")

    with pytest.raises(ValueError):
        Ticket("   ")

    assert Ticket.created() == 0


# --- Task 2.7: Money ---


def test_money_normal_conversions_and_str() -> None:
    """Verify kopecks storage, from_float, from_string, to_float, and __str__."""
    m1 = Money(1250)
    m2 = Money.from_float(12.5)
    m3 = Money.from_string("12.50")

    assert m1.kopecks == 1250
    assert m2.kopecks == 1250
    assert m3.kopecks == 1250
    assert m1.to_float() == pytest.approx(12.5)
    assert str(m1) == "12.50 грн"


def test_money_boundary_zero_and_single_kopeck() -> None:
    """Verify zero amount and single-kopeck formatting."""
    zero_money = Money(0)
    one_kop = Money.from_string("0.01")

    assert zero_money.to_float() == 0.0
    assert str(zero_money) == "0.00 грн"
    assert one_kop.kopecks == 1
    assert str(one_kop) == "0.01 грн"


def test_money_invalid_inputs() -> None:
    """Verify errors for negative values and malformed strings."""
    with pytest.raises(ValueError):
        Money(-1)

    with pytest.raises(ValueError):
        Money.from_float(-5.25)

    with pytest.raises(ValueError):
        Money.from_string("abc")


# --- Task 2.8: Person ---


def test_person_normal_and_from_full_name() -> None:
    """Verify Person construction, from_full_name, full_name(), and initials()."""
    p1 = Person("Ivan", "Koval")
    p2 = Person.from_full_name("Olena Shevchenko")

    assert p1.full_name() == "Ivan Koval"
    assert p1.initials() == "I.K."
    assert p2.full_name() == "Olena Shevchenko"
    assert p2.initials() == "O.S."


def test_person_boundary_extra_spaces_and_single_char() -> None:
    """Verify extra whitespace handling and single-character names."""
    p = Person.from_full_name("   A   B   ")

    assert p.first_name == "A"
    assert p.last_name == "B"
    assert p.full_name() == "A B"
    assert p.initials() == "A.B."


def test_person_invalid_inputs() -> None:
    """Verify errors for empty names or invalid full name strings."""
    with pytest.raises(ValueError):
        Person("", "Koval")

    with pytest.raises(ValueError):
        Person.from_full_name("SingleWord")

    with pytest.raises(ValueError):
        Person.from_full_name("")


# --- Task 2.9: Pizza ---


def test_pizza_normal_chaining_and_separate_toppings() -> None:
    """Verify fluent add() chaining, price calculation, and separate topping lists."""
    p1 = Pizza().add("cheese").add("olives")
    p2 = Pizza(size=40, toppings=["ham"])

    assert p1.toppings == ["cheese", "olives"]
    assert p2.toppings == ["ham"]
    assert p1.price() == Pizza.BASE_PRICES[30] + 20
    assert p2.price() == Pizza.BASE_PRICES[40] + 10


def test_pizza_boundary_no_toppings_and_default_init() -> None:
    """Verify default size/toppings and price with zero toppings."""
    p1 = Pizza()
    p2 = Pizza(size=25, toppings=[])

    assert p1.size == 30
    assert p1.toppings == []
    assert p1.price() == Pizza.BASE_PRICES[30]
    assert p2.price() == Pizza.BASE_PRICES[25]


def test_pizza_invalid_inputs() -> None:
    """Verify errors for unsupported size or empty topping name."""
    with pytest.raises(ValueError):
        Pizza(size=99)

    pizza = Pizza()
    with pytest.raises(ValueError):
        pizza.add("")


# --- Task 2.10: Registry ---


def test_registry_normal_all_find_and_clear() -> None:
    """Verify Registry.all(), Registry.find(), and Registry.clear()."""
    Registry.clear()

    r1 = Registry("alpha")
    r2 = Registry("beta")
    r3 = Registry("gamma")

    all_items = Registry.all()
    assert len(all_items) == 3
    assert [r1, r2, r3] == all_items

    found = Registry.find("beta")
    assert found is r2

    Registry.clear()
    assert Registry.all() == []


def test_registry_boundary_not_found_and_empty_registry() -> None:
    """Verify behavior when registry is empty or target name is missing."""
    Registry.clear()

    assert Registry.all() == []
    assert Registry.find("unknown") is None


def test_registry_invalid_inputs() -> None:
    """Verify validation error when creating Registry item with blank name."""
    Registry.clear()

    with pytest.raises(ValueError):
        Registry("")

    with pytest.raises(ValueError):
        Registry("   ")

    assert Registry.all() == []