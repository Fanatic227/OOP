import pytest

from chat_indirection import ChatRoom, ChatUser
from cinema_grasp import BookingController, BookingRepository, Session, StandardRule, VipRule
from cohesive_tools import Calendar, Stats, TextTools
from course_creator import Course
from currency_variations import CachedRates, FixedRates, Money
from invoice_fabrication import Invoice, InvoiceRepository
from order_expert import Order, OrderLine, Product
from shipping_coupling import Address, City, Customer, Shipping
from tickets_polymorphism import Adult, Child, Group, Senior, total


def test_12_1_information_expert():
    p1 = Product("Book", 100.0)
    p2 = Product("Pen", 20.0)
    order = Order(discount_pct=10.0)
    order.add_line(OrderLine(p1, 2))
    order.add_line(OrderLine(p2, 3))
    assert order._lines[0].subtotal() == 200.0
    assert order.total() == 234.0
    with pytest.raises(ValueError):
        OrderLine(p1, 0)


def test_12_2_creator():
    course = Course("Python OOP", 2)
    course.enroll("Oleh")
    course.enroll("Ira")
    assert course.students() == ("Oleh", "Ira")
    with pytest.raises(ValueError):
        course.enroll("Oleh")
    with pytest.raises(ValueError):
        course.enroll("Max")


def test_12_3_controller():
    from todo_controller import run_ui, TodoController, TodoList

    ctrl = TodoController(TodoList())
    res = run_ui(ctrl, ["add Buy milk", "add Read book", "done 1", "list"])
    assert res[0] == "Added #1: Buy milk"
    assert res[2] == "Done #1: Buy milk"
    assert "[x] Buy milk" in res[3] and "[ ] Read book" in res[3]


def test_12_4_low_coupling():
    ship = Shipping(local_city="Kyiv", local_rate=50.0, remote_rate=120.0)
    cust = Customer("Anna", Address(City("Kyiv"), "Khreshchatyk 1"))

    class CustomDestination:
        def city_name(self) -> str:
            return "Lviv"

    assert ship.cost(cust) == 50.0
    assert ship.cost(CustomDestination()) == 120.0
    assert cust.city_name() == "Kyiv"


def test_12_5_high_cohesion():
    stats = Stats()
    text = TextTools()
    cal = Calendar()
    assert stats.mean([2.0, 4.0, 6.0]) == 4.0 and stats.median([1.0, 3.0, 2.0, 4.0]) == 2.5
    assert text.slugify("Hello, GRASP World!") == "hello-grasp-world" and text.word_count("one two three") == 3
    assert cal.is_leap_year(2024) is True and cal.days_in_month(2025, 2) == 28


def test_12_6_polymorphism():
    tickets = [Adult(), Child(), Senior(), Group(3)]
    assert total(tickets, 100.0) == 100.0 + 50.0 + 70.0 + 270.0
    assert total([], 100.0) == 0.0
    with pytest.raises(ValueError):
        total([Adult()], -5.0)


def test_12_7_pure_fabrication():
    repo = InvoiceRepository()
    repo.save(Invoice("INV-1", 100.0))
    repo.save(Invoice("INV-1", 150.0))
    repo.save(Invoice("INV-2", 50.0))
    assert repo.find("INV-1").amount == 150.0  # type: ignore[union-attr]
    assert repo.total_amount() == 200.0
    assert repo.find("UNKNOWN") is None


def test_12_8_indirection():
    room = ChatRoom()
    u1, u2, u3 = ChatUser("A"), ChatUser("B"), ChatUser("C")
    room.join(u1)
    room.join(u2)
    room.join(u3)
    u1.say("Hi")
    assert u2.inbox == [("A", "Hi")] and u1.inbox == []
    room.leave(u2)
    u1.say("After leave")
    assert len(u2.inbox) == 1 and u3.inbox == [("A", "Hi"), ("A", "After leave")]
    with pytest.raises(RuntimeError):
        u2.say("Outside")


def test_12_9_protected_variations():
    cached = CachedRates(FixedRates({("USD", "UAH"): 41.0}))
    m = Money(10.0, "usd")
    assert m.convert("uah", cached) == Money(410.0, "UAH")
    assert m.convert("UAH", cached) == Money(410.0, "UAH")
    assert cached.provider_calls == 1


def test_12_10_cinema_booking():
    session = Session({"A1", "A2", "B1"}, base_price=200.0)
    ctrl = BookingController(session, BookingRepository())
    ok_res = ctrl.book("A1", StandardRule())
    vip_res = ctrl.book("B1", VipRule())
    dup_res = ctrl.book("A1", StandardRule())
    bad_res = ctrl.book("Z9", StandardRule())
    assert ok_res == {"ok": True, "seat": "A1", "price": 200.0}
    assert vip_res == {"ok": True, "seat": "B1", "price": 300.0}
    assert dup_res["ok"] is False and bad_res["ok"] is False