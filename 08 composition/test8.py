import pytest

from car import Car, Engine
from computer import Computer
from entity import attack, make_orc, make_rock, make_tower
from filesystem import Folder
from library import Book, Library, Reader
from notifier import FakeTransport, Notifier, SmtpTransport
from order import Order
from playlist import Playlist, Song
from stack import Stack
from team import Employee, Team


def test_8_1_car_engine():
    car = Car(150)
    assert isinstance(car._engine, Engine)
    assert car.engine_running is False
    with pytest.raises(RuntimeError):
        car.drive(10)
    car.start()
    assert car.drive(25.5) == 25.5
    car.stop()
    with pytest.raises(ValueError):
        car.drive(-1)


def test_8_2_computer():
    pc = Computer(
        ("Ryzen 7", "8 cores", 350.0),
        ("DDR5", "32GB", 120.0),
        ("NVMe", "1TB", 90.0),
    )
    assert pc.total_price() == 560.0
    assert "Ryzen 7" in pc.spec() and "1TB" in pc.spec()
    with pytest.raises(ValueError):
        Computer(("CPU", "x", -10.0), ("RAM", "8GB", 40.0), ("SSD", "512GB", 50.0))


def test_8_3_library_aggregation():
    b1 = Book("1984", "Orwell")
    b2 = Book("Dune", "Herbert")
    lib = Library([b1, b2])
    reader = Reader("Olena")
    borrowed = reader.borrow(lib, "1984")
    assert borrowed is b1 and not lib.has_book("1984")
    del lib
    assert b1.title == "1984" and b2.title == "Dune"
    new_lib = Library()
    reader.give_back(new_lib, "1984")
    assert new_lib.has_book("1984")


def test_8_4_team_many_to_many():
    e1 = Employee("Max", 1000.0)
    e2 = Employee("Ira", 1500.0)
    t1 = Team("Backend")
    t2 = Team("Core")
    t1.add_member(e1)
    t1.add_member(e2)
    t2.add_member(e1)
    assert t1.total_salary() == 2500.0 and t2.total_salary() == 1000.0
    assert set(e1.teams) == {"Backend", "Core"}
    t1.remove_member(e1)
    assert "Backend" not in e1.teams and t1.total_salary() == 1500.0


def test_8_5_order_composition():
    order = Order()
    order.add("Apple", 2, 5.0)
    order.add("Apple", 3, 5.0)
    order.add("Bread", 1, 20.0)
    assert len(order.lines()) == 2
    assert order.lines()[0].qty == 5 and order.total() == 45.0
    with pytest.raises(AttributeError):
        order.lines()[0].qty = 99  # type: ignore[misc]
    with pytest.raises(ValueError):
        order.add("Milk", 0, 15.0)


def test_8_6_stack_delegation():
    st = Stack()
    for attr in ("append", "insert", "sort"):
        assert not hasattr(st, attr)
    assert st.size() == 0
    st.push("first")
    st.push("second")
    assert st.peek() == "second" and st.size() == 2
    assert st.pop() == "second" and st.pop() == "first"
    with pytest.raises(IndexError):
        st.pop()


def test_8_7_notifier_di():
    fake = FakeTransport()
    smtp = SmtpTransport()
    notifier = Notifier(fake)
    notifier.notify("user@test.ua", "Alert!")
    assert fake.messages == [("user@test.ua", "Alert!")]
    assert Notifier(smtp)._transport is smtp
    with pytest.raises(ValueError):
        notifier.notify("", "msg")


def test_8_8_entity_components():
    orc = make_orc(hp=100, damage=25)
    tower = make_tower(hp=200, damage=40)
    rock = make_rock(hp=120)
    assert attack(orc, rock) == 25 and rock.health is not None and rock.health.hp == 95
    assert attack(rock, orc) == 0 and orc.health is not None and orc.health.hp == 100
    assert attack(tower, orc) == 40 and orc.health.hp == 60


def test_8_9_recursive_folder():
    root = Folder("root")
    root.add_file("readme.md", 10)
    sub = root.add_folder("src")
    sub.add_file("main.py", 30)
    nested = sub.add_folder("pkg")
    nested.add_file("util.py", 20)
    assert root.total_size() == 60 and root.count_files() == 3
    assert root.find("util.py") == "root/src/pkg/util.py"
    assert root.find("missing.txt") is None
    assert Folder("empty").total_size() == 0


def test_8_10_playlist_copies():
    s1 = Song("Song A", "Artist")
    orig = Playlist("Mix", [s1])
    shallow = orig.shallow_copy()
    deep = orig.deep_copy()
    shallow.songs[0].title = "Changed In Shallow"
    assert orig.songs[0].title == "Changed In Shallow"
    deep.songs[0].title = "Changed In Deep"
    assert orig.songs[0].title == "Changed In Shallow"
    assert deep.songs[0].title == "Changed In Deep"