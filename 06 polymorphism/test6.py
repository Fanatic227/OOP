import pytest

from battle import Archer, battle, Character, Mage, Warrior
from chorus import chorus, Duck, Person, Robot
from generic import largest as poly_largest, TypedList
from dispatch import Calculator, describe
from document import Document, Html, Markdown, PlainText
from formatter import CensorFormatter, Pipeline, ReverseFormatter, TrimFormatter, UpperFormatter
from media import Media, MediaQueue, Podcast, Song, Video
from notifier import broadcast, EmailNotifier, Notifier, PushNotifier, SmsNotifier
from payment import Card, cheapest, Crypto, PaymentMethod, PayPal
from shape import Circle, largest as largest_shape, Rectangle, Shape, sort_by_area, total_area, Triangle


def test_6_1_shapes():
    shapes: list[Shape] = [Circle(2), Rectangle(3, 4), Triangle(3, 4, 5)]
    assert all(isinstance(s, Shape) for s in shapes)
    assert total_area(shapes) == pytest.approx(12.5663706 + 12.0 + 6.0)
    assert isinstance(largest_shape(shapes), Circle)
    assert [round(s.area(), 1) for s in sort_by_area(shapes)] == [6.0, 12.0, 12.6]
    assert total_area([]) == 0.0 and largest_shape([]) is None
    with pytest.raises(ValueError):
        Circle(0)


def test_6_2_notifiers():
    notifiers: list[Notifier] = [EmailNotifier(), SmsNotifier(), PushNotifier()]
    msg = "A" * 30
    res = broadcast(notifiers, "user@example.com", msg)
    assert len(res) == 3
    assert res[1] == "SMS to user@example.com: " + "A" * 20
    assert broadcast([], "x", "") == []
    with pytest.raises(ValueError):
        broadcast(notifiers, "  ", "hi")


def test_6_3_chorus():
    objs: list[object] = [Duck(), Robot(), Person("Hello!"), 123, object()]
    assert chorus(objs) == ["Quack!", "01001001", "Hello!"]
    assert chorus([]) == []
    assert chorus([None]) == []


def test_6_4_payments():
    methods: list[PaymentMethod] = [Card(), PayPal(), Crypto()]
    assert Card().pay(100) == (101.5, 1.5)
    assert PayPal().pay(100) == (108.0, 8.0)
    assert Crypto().pay(100) == (100.5, 0.5)
    assert isinstance(cheapest(methods, 100), Crypto)
    with pytest.raises(ValueError):
        Card().pay(0)


def test_6_5_pipeline():
    pipe = Pipeline([TrimFormatter(), CensorFormatter(["bad"]), UpperFormatter(), ReverseFormatter()])
    assert pipe.run("  bad idea  ") == "AEDI ***"
    assert Pipeline([]).run("raw") == "raw"
    assert TrimFormatter().format("   ") == ""


def test_6_6_dispatch_calc():
    assert describe(10) == "int(10)"
    assert describe("abc") == "str(len=3)"
    assert describe(set()) == "other(set)"
    calc = Calculator()
    assert calc.add(1, 2.5, 3) == 6.5
    assert calc.add("py", "thon") == "python"
    with pytest.raises(TypeError):
        calc.add(1, "mixed")


def test_6_7_media_queue():
    q = MediaQueue()
    items: list[Media] = [Song("Track", 180), Podcast("Ep 1", 600), Video("Clip", 120)]
    for item in items:
        q.add(item)
    assert q.total_duration() == 900
    assert len(q.play_all()) == 3
    assert MediaQueue().total_duration() == 0


def test_6_8_parametric():
    assert poly_largest([3, 9, 1]) == 9
    assert poly_largest(["b", "aaa", "cc"], key=len) == "aaa"
    nums = TypedList(int)
    nums.append(5)
    assert len(nums) == 1
    with pytest.raises(TypeError):
        nums.append("wrong")  # type: ignore[arg-type]


def test_6_9_documents():
    elements: list[tuple[str, object]] = [
        ("heading", "Title"),
        ("paragraph", "Intro"),
        ("list", ["one", "two"]),
    ]
    renderers: list[Document] = [PlainText(), Markdown(), Html()]
    outputs = [r.render(elements) for r in renderers]
    assert outputs[0].startswith("TITLE")
    assert outputs[1].startswith("# Title")
    assert outputs[2] == "<h1>Title</h1><p>Intro</p><ul><li>one</li><li>two</li></ul>"


def test_6_10_battle():
    def make_team() -> list[Character]:
        rolls = iter([False, True, False, False])
        return [
            Warrior("Thor", 20),
            Mage("Merlin", 10, mana=10, mana_cost=10, bonus=15),
            Archer("Robin", 15, miss_fn=lambda: next(rolls)),
        ]

    assert battle(make_team(), 60) == 1
    assert battle(make_team(), 75) == 2
    assert battle(make_team(), 0) == 0
    with pytest.raises(ValueError):
        battle([], 50)