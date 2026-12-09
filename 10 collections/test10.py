import pytest

from analytics import dept_totals, Employee, group_by, sort_employees, top_n
from bst import BST
from cart import Cart
from inventory import Inventory
from money import Money
from records import move_point, Point, point_to_dict, Student
from sequences import Countdown, Fibonacci
from sorted_list import SortedList
from streams import chunks, primes, take, windows
from tasks import by_status, next_task, Priority, Status, Task


def test_10_1_dataclass_records():
    pts = [Point(2, 1), Point(1, 5), Point(1, 2)]
    assert sorted(pts) == [Point(1, 2), Point(1, 5), Point(2, 1)]
    assert point_to_dict(Point(3, 4)) == {"x": 3, "y": 4}
    assert move_point(Point(3, 4), 1, -2) == Point(4, 2)
    s1 = Student("Oleh", grades=[10])
    s2 = Student("Ira", grades=[12])
    assert s1.grades is not s2.grades and "Oleh" in repr(s1)


def test_10_2_frozen_money():
    m1 = Money(100, "uah")
    m2 = Money(50.5, "UAH")
    total = m1.add(m2)
    assert total == Money(150.5, "UAH")
    assert len({m1, Money(100, "UAH")}) == 1
    assert {m1: "ok"}[Money(100, "UAH")] == "ok"
    with pytest.raises(AttributeError):
        m1.amount = 200  # type: ignore[misc]
    with pytest.raises(ValueError):
        m1.add(Money(10, "USD"))


def test_10_3_cart_isolation():
    c1 = Cart()
    c2 = Cart()
    c1.add("Book", 15.0, 2)
    c1.add("Book", 15.0, 1)
    assert c1.total() == 45.0
    assert c2.items == [] and c2.total() == 0.0
    with pytest.raises(ValueError):
        c1.add("Book", 15.0, 0)


def test_10_4_iterators():
    fib = Fibonacci(5)
    assert list(fib) == [0, 1, 1, 2, 3]
    assert list(fib) == []
    cd = Countdown(3)
    assert list(cd) == [3, 2, 1]
    assert list(cd) == [3, 2, 1]
    assert list(Fibonacci(0)) == []


def test_10_5_lazy_generators():
    triggered = False

    def boom_iterable():
        nonlocal triggered
        triggered = True
        yield 999

    gen_take = take(boom_iterable(), 1)
    assert triggered is False
    assert list(gen_take) == [999] and triggered is True

    assert list(chunks([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(windows([1, 2, 3, 4], 2)) == [(1, 2), (2, 3), (3, 4)]
    assert list(take(primes(), 5)) == [2, 3, 5, 7, 11]


def test_10_6_sorted_list():
    sl = SortedList([10, 2, 7, 2])
    assert list(sl) == [2, 2, 7, 10]
    assert (7 in sl) is True and (5 in sl) is False
    sl.remove(2)
    assert len(sl) == 3 and "SortedList" in repr(sl)
    with pytest.raises(ValueError):
        sl.remove(999)


def test_10_7_bst():
    tree = BST([5, 3, 8, 1, 4, 9])
    assert list(tree.inorder()) == [1, 3, 4, 5, 8, 9]
    assert (4 in tree) is True and (100 in tree) is False
    assert len(tree) == 6 and tree.min() == 1 and tree.max() == 9 and tree.height() == 3
    assert BST().height() == 0


def test_10_8_tasks_enums():
    t1 = Task("Fix bug", Priority.HIGH, Status.TODO)
    t2 = Task("Write docs", Priority.CRITICAL, Status.TODO)
    t3 = Task("Done item", Priority.CRITICAL, Status.DONE)
    assert next_task([t1, t2, t3]) is t2
    t1.advance()
    assert t1.status == Status.DOING
    assert len(by_status([t1, t2, t3], Status.TODO)) == 1
    with pytest.raises(ValueError):
        t3.advance()


def test_10_9_analytics():
    emps = [
        Employee("A", "IT", 1000),
        Employee("B", "IT", 2000),
        Employee("C", "HR", 1500),
    ]
    ordered = sort_employees(emps)
    assert [e.name for e in ordered] == ["C", "B", "A"]
    assert [e.name for e in top_n(emps, 2)] == ["B", "C"]
    assert dept_totals(emps) == {"IT": 3000.0, "HR": 1500.0}
    assert len(group_by(emps, lambda e: e.dept)["IT"]) == 2


def test_10_10_inventory():
    inv = Inventory({"SKU-1": 3})
    inv["SKU-2"] = 7
    inv.update({"SKU-1": 5})
    assert inv.get("SKU-1") == 5 and inv.total() == 12
    assert dict(inv.items()) == {"SKU-1": 5, "SKU-2": 7}
    assert inv == Inventory({"SKU-2": 7, "SKU-1": 5})
    assert inv.pop("SKU-2") == 7 and inv.total() == 5
    with pytest.raises(ValueError):
        inv["SKU-3"] = -1