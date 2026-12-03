import pytest

from book import Book
from car import Car
from counter import Counter
from library import Library
from light_switch import LightSwitch
from point import Point
from product import Product
from rectangle import Rectangle
from stack import Stack
from student import Student


# --- 1.1 Point ---
def test_point_normal_distance_and_move():
    p1 = Point(0, 0)
    p2 = Point(3, 4)
    assert p1.is_origin() is True
    assert p1.distance_to(p2) == pytest.approx(5.0)
    p2.move(1, 2)
    assert (p2.x, p2.y) == (4.0, 6.0)


def test_point_boundary_near_origin():
    p = Point(1e-12, -1e-12)
    assert p.is_origin() is True
    p.move(10, 0)
    assert p.is_origin() is False


def test_point_invalid_input():
    with pytest.raises(TypeError):
        Point("abc", 0)  # type: ignore[arg-type]
    p = Point(1, 1)
    with pytest.raises(TypeError):
        p.distance_to("not_a_point")  # type: ignore[arg-type]


# --- 1.2 Rectangle ---
def test_rectangle_normal():
    rect = Rectangle(6, 3)
    assert rect.area() == 18.0
    assert rect.perimeter() == 18.0
    assert rect.is_square() is False


def test_rectangle_boundary_square():
    sq = Rectangle(5, 5)
    assert sq.is_square() is True
    assert sq.area() == 25.0


def test_rectangle_invalid():
    with pytest.raises(ValueError):
        Rectangle(0, 5)
    with pytest.raises(ValueError):
        Rectangle(4, -2)


# --- 1.3 Counter ---
def test_counter_normal_and_reset():
    cnt = Counter()
    cnt.increment()
    cnt.increment()
    assert cnt.value() == 2
    cnt.decrement()
    assert cnt.value() == 1
    cnt.reset()
    assert cnt.value() == 0


def test_counter_boundary_not_below_zero():
    cnt = Counter()
    assert cnt.decrement() == 0
    assert cnt.value() == 0


def test_counter_independence():
    c1 = Counter()
    c2 = Counter()
    c1.increment()
    assert c1.value() == 1
    assert c2.value() == 0


# --- 1.4 Book ---
def test_book_normal_read_and_progress():
    book = Book("The City", "Valerian Pidmohylnyi", 200)
    book.read(50)
    assert book.current_page == 50
    assert book.progress() == pytest.approx(25.0)
    assert book.is_finished() is False


def test_book_boundary_over_read_and_finish():
    book = Book("Shadows of Forgotten Ancestors", "Mykhailo Kotsiubynsky", 100)
    book.read(150)
    assert book.current_page == 100
    assert book.progress() == pytest.approx(100.0)
    assert book.is_finished() is True


def test_book_invalid():
    with pytest.raises(ValueError):
        Book("", "Author", 100)
    book = Book("Title", "Author", 50)
    with pytest.raises(ValueError):
        book.read(-5)


# --- 1.5 Student ---
def test_student_normal():
    st = Student("Ivan", [80, 90, 70])
    st.add_grade(100)
    assert st.average() == pytest.approx(85.0)
    assert st.best() == 100.0
    assert st.has_debt() is False


def test_student_boundary_empty_and_debt():
    st_empty = Student("Maria")
    assert st_empty.average() == 0.0
    assert st_empty.best() is None
    assert st_empty.has_debt() is False

    st_debt = Student("Petro", [60, 59])
    assert st_debt.has_debt() is True


def test_student_invalid_grade():
    st = Student("Oleh")
    with pytest.raises(ValueError):
        st.add_grade(150)
    with pytest.raises(ValueError):
        st.add_grade(-1)


# --- 1.6 LightSwitch ---
def test_light_switch_normal():
    sw = LightSwitch()
    assert sw.is_on() is False
    assert sw.toggle() is True
    assert sw.is_on() is True
    assert sw.switches() == 1


def test_light_switch_boundary_multiple_toggles():
    sw = LightSwitch(is_on=True)
    sw.toggle()
    sw.toggle()
    assert sw.is_on() is True
    assert sw.switches() == 2


def test_light_switch_invalid():
    with pytest.raises(TypeError):
        LightSwitch("on")  # type: ignore[arg-type]


# --- 1.7 Stack ---
def test_stack_normal():
    st = Stack()
    st.push(10)
    st.push(20)
    assert st.size() == 2
    assert st.peek() == 20
    assert st.pop() == 20
    assert st.pop() == 10


def test_stack_boundary_empty():
    st = Stack()
    assert st.is_empty() is True
    assert st.pop() is None
    assert st.peek() is None
    assert st.size() == 0


def test_stack_invalid():
    st = Stack()
    with pytest.raises(TypeError):
        st.push("42")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        st.push(True)  # type: ignore[arg-type]


# --- 1.8 Product ---
def test_product_normal():
    prod = Product("Headphones", 1000.0, discount=15.0)
    assert prod.final_price() == pytest.approx(850.0)
    assert prod.total(3) == pytest.approx(2550.0)


def test_product_boundary_zero_and_full_discount():
    prod = Product("Keyboard", 500.0)
    assert prod.final_price() == pytest.approx(500.0)
    prod.set_discount(100)
    assert prod.final_price() == pytest.approx(0.0)
    assert prod.total(0) == pytest.approx(0.0)


def test_product_invalid():
    prod = Product("Mouse", 300.0)
    with pytest.raises(ValueError):
        prod.set_discount(-5)
    with pytest.raises(ValueError):
        prod.set_discount(101)
    with pytest.raises(ValueError):
        prod.total(-1)


# --- 1.9 Car ---
def test_car_normal_drive_and_refuel():
    car = Car("Toyota", tank_capacity=50.0, fuel=20.0, consumption_per_100km=8.0)
    assert car.range_left() == pytest.approx(250.0)
    assert car.drive(100.0) == pytest.approx(100.0)
    assert car.fuel == pytest.approx(12.0)
    assert car.refuel(15.0) == pytest.approx(27.0)


def test_car_boundary_insufficient_fuel_and_over_refuel():
    car = Car("Honda", tank_capacity=40.0, fuel=5.0, consumption_per_100km=10.0)
    assert car.drive(200.0) == pytest.approx(50.0)
    assert car.fuel == pytest.approx(0.0)
    assert car.refuel(100.0) == pytest.approx(40.0)


def test_car_invalid():
    with pytest.raises(ValueError):
        Car("Ford", tank_capacity=50.0, fuel=60.0, consumption_per_100km=7.0)
    car = Car("Ford", tank_capacity=50.0, fuel=20.0, consumption_per_100km=7.0)
    with pytest.raises(ValueError):
        car.drive(-10)


# --- 1.10 Library ---
def test_library_normal():
    b1 = Book("Book A", "Author 1", 120)
    b2 = Book("Book B", "Author 1", 300)
    b3 = Book("Book C", "Author 2", 200)
    lib = Library([b1, b2])
    lib.add(b3)

    assert len(lib.find("author 1")) == 2
    assert lib.total_pages() == 620
    assert lib.longest() is b2


def test_library_boundary_empty():
    lib = Library()
    assert lib.total_pages() == 0
    assert lib.longest() is None
    assert lib.find("Unknown Author") == []


def test_library_invalid():
    lib = Library()
    with pytest.raises(TypeError):
        lib.add("not a book")  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        lib.find("   ")