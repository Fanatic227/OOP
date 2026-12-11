import pytest

from adapters import LegacySensor, LoggerAdapter, OldLogger, SensorAdapter
from beverages import Caramel, Espresso, Milk, Sugar, Tea
from config import AppConfig
from editor import DeleteCommand, History, InsertCommand, TextEditor
from pizza import PizzaBuilder, PizzaDirector
from shapes import Shape, ShapeFactory
from sorting import BubbleSort, CountingSort, InsertionSort, MergeSort, Sorter
from stocks import AlertObserver, PriceLogger, Stock
from store import (
    AddItemCommand,
    CartCheckout,
    Cart as StoreCart,
    CartObserver,
    CommandHistory,
    GiftWrapDecorator,
    Product,
    ProductFactory,
    RemoveItemCommand,
    TenPercentDiscount,
)
from workflow import InvalidTransition, Order


def test_13_1_singleton_config():
    c1 = AppConfig()
    c1.reset()
    c2 = AppConfig()
    assert c1 is c2
    c1.set("env", "prod")
    assert c2.get("env") == "prod" and c2.get("missing", "fallback") == "fallback"
    with pytest.raises(ValueError):
        c1.set("   ", 1)


def test_13_2_factory_shapes():
    factory = ShapeFactory()

    class Triangle(Shape):
        def area(self) -> float:
            return 6.0

    factory.register("triangle", lambda: Triangle())
    assert factory.create("circle", 2.0).area() == pytest.approx(12.5664)
    assert factory.create("square", 3.0).area() == 9.0
    assert factory.create("triangle").area() == 6.0
    with pytest.raises(ValueError):
        factory.create("unknown")


def test_13_3_builder_pizza():
    director = PizzaDirector(PizzaBuilder())
    margherita = director.margherita()
    assert margherita.size == "medium" and "basil" in margherita.toppings
    with pytest.raises(Exception):
        margherita.size = "large"  # type: ignore[misc]
    with pytest.raises(ValueError):
        PizzaBuilder().size("small").build()


def test_13_4_adapters():
    sensor = SensorAdapter(LegacySensor(77.0))
    old_log = OldLogger()
    logger = LoggerAdapter(old_log, level="WARN")
    assert sensor.celsius() == 25.0
    logger.log("Low battery")
    assert old_log.lines == ["[WARN] Low battery"]
    assert SensorAdapter(LegacySensor(32.0)).celsius() == 0.0


def test_13_5_decorator_beverages():
    drink = Sugar(Sugar(Milk(Espresso())))
    assert drink.cost() == 40.0 + 10.0 + 5.0 + 5.0
    assert drink.description() == "Espresso, Milk, Sugar, Sugar"
    plain_tea = Caramel(Tea())
    assert plain_tea.cost() == 45.0


def test_13_6_strategy_sorter():
    data = [5, 1, 4, 2]
    counter = CountingSort()
    sorter = Sorter(BubbleSort())
    assert sorter.run(data) == [1, 2, 4, 5]
    sorter.set_strategy(InsertionSort())
    assert sorter.run(data) == [1, 2, 4, 5]
    sorter.set_strategy(MergeSort())
    assert sorter.run([]) == []
    sorter.set_strategy(counter)
    assert sorter.run(data) == [1, 2, 4, 5] and counter.comparisons > 0


def test_13_7_observer_stock():
    stock = Stock("AAPL", 100.0)
    log = PriceLogger()
    alert = AlertObserver(120.0)
    stock.attach(log)
    stock.attach(alert)
    stock.price = 110.0
    stock.price = 130.0
    stock.detach(alert)
    stock.price = 150.0
    assert len(log.history) == 3 and alert.alerts == [("AAPL", 130.0)]
    with pytest.raises(ValueError):
        stock.price = -10.0


def test_13_8_command_editor():
    ed = TextEditor("Hello")
    hist = History()
    hist.execute(InsertCommand(ed, 5, " World"))
    assert ed.text == "Hello World"
    hist.execute(DeleteCommand(ed, 5, 6))
    assert ed.text == "Hello"
    assert hist.undo() is True and ed.text == "Hello World"
    assert hist.redo() is True and ed.text == "Hello"
    with pytest.raises(IndexError):
        hist.execute(InsertCommand(ed, 999, "!"))


def test_13_9_state_order():
    order = Order("ORD-9")
    assert order.state == "New"
    order.pay()
    assert order.state == "Paid"
    order.ship()
    assert order.state == "Shipped"
    order.deliver()
    assert order.state == "Delivered"
    with pytest.raises(InvalidTransition):
        order.cancel()

    cancellable = Order("ORD-10")
    cancellable.pay()
    cancellable.cancel()
    assert cancellable.state == "Cancelled"


def test_13_10_store_mini_project():
    events: list[str] = []

    class AuditListener(CartObserver):
        def on_cart_change(self, event: str, product: Product) -> None:
            events.append(f"{event}:{product.title}")

    factory = ProductFactory()
    book = factory.create("book", "Patterns", 100.0)       # 105.0
    laptop = factory.create("electronics", "Laptop", 200.0) # 240.0

    cart = StoreCart()
    cart.attach(AuditListener())
    history = CommandHistory()
    history.execute(AddItemCommand(cart, book))
    history.execute(AddItemCommand(cart, laptop))
    history.execute(RemoveItemCommand(cart, book))
    history.undo()

    checkout = GiftWrapDecorator(CartCheckout(cart, TenPercentDiscount()), wrap_fee=25.0)
    assert checkout.total() == round((105.0 + 240.0) * 0.90 + 25.0, 2)
    assert events == ["added:Patterns", "added:Laptop", "removed:Patterns", "added:Patterns"]