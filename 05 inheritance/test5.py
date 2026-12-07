import pytest

from account import Account, CheckingAccount, SavingsAccount
from animal import Animal, Cat, Cow, Dog
from duck import Duck, Flyer, Swimmer, Walker
from employee import Developer, Employee, Manager, total_payroll
from inventory import Armor, Inventory, Item, Potion, Weapon
from mixins import Book, EqMixin, Point, ReprMixin
from person import Person, Student, Teacher, get_students
from shape import Rectangle, Shape, Square
from stack import CountingStack, LimitedStack, Stack, StackOverflowError
from vehicle import Bike, Car, Truck, Vehicle


def test_5_1_animal():
    dog = Dog("Rex", "shepherd")
    cat = Cat("Misty")
    cow = Cow("Bessie")
    assert isinstance(dog, Animal) and isinstance(cat, Animal) and isinstance(cow, Animal)
    assert "Woof!" in dog.intro() and "shepherd" in dog.intro()
    assert cat.intro() == "Misty says Meow!"
    with pytest.raises(ValueError):
        Animal("   ")


def test_5_2_vehicle():
    car = Car("Toyota", 120)
    bike = Bike("Trek", 25)
    truck = Truck("MAN", 90, 12000)
    assert isinstance(car, Vehicle) and isinstance(bike, Vehicle) and isinstance(truck, Vehicle)
    assert car.wheels() == 4 and bike.wheels() == 2 and truck.wheels() == 6
    assert "12000" in truck.describe()
    with pytest.raises(ValueError):
        Truck("MAN", -10, 500)


def test_5_3_payroll():
    mgr = Manager("Alice", 2000, 500)
    dev = Developer("Bob", 1800, level=3)
    emp = Employee("Eve", 1000)
    assert isinstance(mgr, Employee) and isinstance(dev, Employee)
    assert mgr.pay() == 2500.0 and dev.pay() == 3000.0
    assert total_payroll([mgr, dev, emp]) == 6500.0
    assert total_payroll([]) == 0.0
    with pytest.raises(ValueError):
        Developer("Bob", 1000, level=99)


def test_5_4_shape_square():
    sq = Square(5)
    rect = Rectangle(3, 4)
    assert isinstance(sq, Square) and isinstance(sq, Rectangle) and isinstance(sq, Shape)
    assert sq.area() == 25.0 and rect.area() == 12.0
    assert sq.width == 5.0 and sq.height == 5.0
    with pytest.raises(ValueError):
        Square(0)


def test_5_5_accounts():
    sav = SavingsAccount(1000, 0.1)
    chk = CheckingAccount(200, overdraft_limit=300)
    assert isinstance(sav, Account) and isinstance(chk, Account)
    assert sav.add_interest() == pytest.approx(1100.0)
    assert chk.withdraw(450) == -250.0
    with pytest.raises(ValueError):
        chk.withdraw(100)


def test_5_6_person_students():
    s1 = Student("Koval", 19, "CS-21")
    s2 = Student("Melnyk", 20, "CS-21")
    t1 = Teacher("Bondar", 45, "OOP")
    people: list[Person] = [s1, t1, s2]
    assert isinstance(s1, Person) and isinstance(t1, Person)
    assert "CS-21" in s1.info() and "OOP" in t1.info()
    assert get_students(people) == [s1, s2]
    with pytest.raises(ValueError):
        Student("Koval", -1, "CS-21")


def test_5_7_duck_mro():
    duck = Duck()
    assert isinstance(duck, Duck)
    assert isinstance(duck, Flyer) and isinstance(duck, Swimmer) and isinstance(duck, Walker)
    assert duck.move() == ["fly", "swim", "walk"]
    assert Duck.mro_names()[:4] == ["Duck", "Flyer", "Swimmer", "Walker"]


def test_5_8_mixins():
    p1 = Point(1, 2)
    p2 = Point(1, 2)
    b1 = Book("Clean Code", "Martin")
    assert isinstance(p1, ReprMixin) and isinstance(b1, EqMixin)
    assert p1 == p2 and p1 != Point(2, 1)
    assert "Point(x=1, y=2)" == repr(p1)
    with pytest.raises(ValueError):
        Book("", "Martin")


def test_5_9_stacks():
    lim = LimitedStack(2)
    cnt = CountingStack()
    assert isinstance(lim, Stack) and isinstance(cnt, Stack)
    lim.push("a")
    lim.push(None)
    assert len(lim) == 2
    cnt.push(1)
    cnt.push(2)
    cnt.pop()
    assert cnt.push_count == 2
    with pytest.raises(StackOverflowError):
        lim.push("overflow")


def test_5_10_inventory():
    inv = Inventory()
    sword = Weapon("Excalibur", 4.5, 50)
    dagger = Weapon("Dirk", 1.0, 20)
    potion = Potion("Heal", 0.5, 30)
    shield = Armor("Aegis", 6.0, 25)
    for obj in (sword, dagger, potion, shield):
        inv.add(obj)
    assert isinstance(sword, Item) and isinstance(shield, Item)
    assert inv.total_weight() == pytest.approx(12.0)
    assert inv.of_type(Weapon) == [sword, dagger]
    assert inv.strongest_weapon() is sword
    assert Inventory().strongest_weapon() is None
    with pytest.raises(TypeError):
        inv.add("not_an_item")  # type: ignore[arg-type]