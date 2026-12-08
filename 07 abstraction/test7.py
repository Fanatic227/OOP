import io
import pytest

from countdown import Countdown
from drawable import Circle as DrawableCircle, Drawable, Label, render_all
from io_streams import copy, MemoryFile, Readable, ReadOnlyFile, Writable
from logger import ListLogger, Logger, NullLogger, OrderService, StreamLogger
from plugin import Plugin, PluginManager
from report import InventoryReport, Report, SalesReport
from repository import InMemoryRepository, Repository, Student
from shape import Circle as ShapeCircle, Rect, Shape
from storage import backup, CountingStorage, MemoryStorage, Storage
from vehicle import Bicycle, Car, Plane, Vehicle


def test_7_1_shapes():
    with pytest.raises(TypeError):
        Shape()  # type: ignore[abstract]
    shapes: list[Shape] = [Rect(3, 4), ShapeCircle(2)]
    assert all(isinstance(s, Shape) for s in shapes)
    assert shapes[0].area() == 12.0 and shapes[0].perimeter() == 14.0
    assert "Rect:" in shapes[0].describe()
    with pytest.raises(ValueError):
        Rect(0, 5)


def test_7_2_reports():
    with pytest.raises(TypeError):
        Report()  # type: ignore[abstract]
    reports: list[Report] = [
        SalesReport({"book": 100.0, "pen": 25.5}),
        InventoryReport({"book": 10}),
    ]
    sales_out = reports[0].build()
    inv_out = reports[1].build()
    assert "Total: 125.50" in sales_out
    assert "--- End of report ---" in inv_out
    assert SalesReport({}).build().endswith("Total: 0.00")
    with pytest.raises(ValueError):
        SalesReport({"bad": -1.0})


def test_7_3_storage():
    with pytest.raises(TypeError):
        Storage()  # type: ignore[abstract]
    src = CountingStorage(MemoryStorage())
    dst = MemoryStorage()
    src.save("a", 1)
    src.save("b", 2)
    assert backup(src, dst) == 2
    assert dst.load("a") == 1 and dst.keys() == ["a", "b"]
    src.delete("a")
    with pytest.raises(KeyError):
        src.load("a")


def test_7_4_vehicles():
    with pytest.raises(TypeError):
        Vehicle()  # type: ignore[abstract]
    vehicles: list[Vehicle] = [Car(100), Bicycle(20), Plane(800)]
    assert vehicles[0].travel_time(200) == 2.0
    assert vehicles[1].travel_time(0) == 0.0
    assert vehicles[2].travel_time(1600) == 2.0
    with pytest.raises(ValueError):
        Car(100).travel_time(-5)


def test_7_5_drawable_protocol():
    c = DrawableCircle(3)
    lbl = Label("Hi")
    assert isinstance(c, Drawable) and isinstance(lbl, Drawable)
    rendered = render_all([c, "not_drawable", lbl, 42])
    assert rendered == ["Circle(r=3)", "Label('Hi')"]
    assert render_all([]) == []


def test_7_6_repository():
    with pytest.raises(TypeError):
        Repository()  # type: ignore[abstract]
    repo: Repository = InMemoryRepository()
    s1 = Student(1, "Anna")
    s2 = Student(2, "Oleh")
    repo.add(s1)
    repo.add(s2)
    assert repo.get(1) == s1 and len(repo.all()) == 2
    repo.remove(1)
    with pytest.raises(KeyError):
        repo.get(1)
    with pytest.raises(ValueError):
        repo.add(Student(2, "Duplicate"))


def test_7_7_logger_service():
    with pytest.raises(TypeError):
        Logger()  # type: ignore[abstract]
    buf = io.StringIO()
    list_log = ListLogger()
    for lg in (list_log, StreamLogger(buf), NullLogger()):
        svc = OrderService(lg)
        assert svc.place_order("ORD-1", 50.0) is True
        assert svc.place_order("ORD-2", 0.0) is False
    assert list_log.entries[0][0] == "INFO" and list_log.entries[1][0] == "ERROR"
    assert "[INFO] Order ORD-1" in buf.getvalue()


def test_7_8_countdown():
    cd = Countdown(3)
    assert list(cd) == [3, 2, 1]
    assert 2 in cd and 5 not in cd
    assert cd.index(1) == 2 and cd.count(3) == 1
    assert len(Countdown(0)) == 0
    with pytest.raises(IndexError):
        _ = cd[3]


def test_7_9_plugins():
    with pytest.raises(TypeError):
        Plugin()  # type: ignore[abstract]

    class UpperPlugin(Plugin):
        @property
        def name(self) -> str:
            return "upper"

        def run(self, data: str) -> str:
            return data.upper()

    class BangPlugin(Plugin):
        @property
        def name(self) -> str:
            return "bang"

        def run(self, data: str) -> str:
            return f"{data}!"

    mgr = PluginManager()
    mgr.register(UpperPlugin)
    mgr.register(BangPlugin)
    assert mgr.names() == ["upper", "bang"]
    assert mgr.run_all("ok") == "OK!"
    with pytest.raises(TypeError):
        mgr.register(str)  # type: ignore[arg-type]


def test_7_10_io_streams():
    with pytest.raises(TypeError):
        Readable()  # type: ignore[abstract]
    with pytest.raises(TypeError):
        Writable()  # type: ignore[abstract]
    src = MemoryFile("hello")
    dst = MemoryFile()
    ro = ReadOnlyFile("readonly")
    assert isinstance(ro, Readable) and not isinstance(ro, Writable)
    copy(src, dst)
    assert dst.read() == "hello"
    copy(ro, dst)
    assert dst.read() == "readonly"
    with pytest.raises(TypeError):
        copy(src, ro)
    with pytest.raises(TypeError):
        copy(123, dst)