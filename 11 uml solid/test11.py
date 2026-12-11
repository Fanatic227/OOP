import pytest

from devices import MultiFunction, OldPrinter, run_print_job
from geometry_solid import Circle, Rectangle, stretch
from library_loan import (
    Book,
    BookNotFoundError,
    BookUnavailableError,
    InvalidLoanError,
    Library,
    Member,
    MemberNotRegisteredError,
)
from ordering import FakeNotifier, InMemoryRepository, OrderService
from payroll import (
    DeveloperSalary,
    Employee,
    EmployeeRepository,
    ManagerSalary,
    Payroll,
    PayslipFormatter,
)
from pricing import (
    EmployeeDiscount,
    price,
    RegularDiscount,
    StudentDiscount,
    VipDiscount,
)
from registration import (
    AgeValidator,
    DomainAllowlistValidator,
    EmailValidator,
    FakeNotifier as RegFakeNotifier,
    InMemoryUserRepository,
    RegistrationError,
    RegistrationService,
    User,
)
from reporting import CsvFormatter, MemorySaver, ReportData, TextFormatter


def test_11_1_library_lending():
    lib = Library()
    member = Member("Anna")
    guest = Member("Guest")
    book = Book("Clean Architecture", "Martin")
    lib.register(member)
    lib.add_book(book)

    loan = lib.lend(member, "Clean Architecture")
    assert not book.available and len(lib.loans()) == 1
    with pytest.raises(BookUnavailableError):
        lib.lend(member, "Clean Architecture")
    with pytest.raises(BookNotFoundError):
        lib.lend(member, "No Such Book")
    with pytest.raises(MemberNotRegisteredError):
        lib.lend(guest, "Clean Architecture")
    lib.return_book(loan)
    assert book.available and loan.returned
    with pytest.raises(InvalidLoanError):
        lib.return_book(loan)


def test_11_4_srp_reporting():
    data = ReportData("Q1", [10.0, 20.0, 30.0])
    saver = MemorySaver()
    saver.save("text", TextFormatter().format(data))
    saver.save("csv", CsvFormatter().format(data))
    assert "Sum: 60.00" in saver.saved["text"]
    assert "Q1,60.00,20.00" in saver.saved["csv"]
    assert ReportData("Zero", []).average() == 0.0
    with pytest.raises(ValueError):
        ReportData("", [5.0])


def test_11_5_ocp_discounts():
    assert price(RegularDiscount(), 100.0) == 100.0
    assert price(VipDiscount(), 100.0) == 80.0
    assert price(StudentDiscount(), 100.0) == 85.0
    assert price(EmployeeDiscount(), 100.0) == 75.0
    assert price(VipDiscount(), 0.0) == 0.0
    with pytest.raises(ValueError):
        price(StudentDiscount(), -1.0)


def test_11_6_lsp_shapes():
    rect = Rectangle(2.0, 3.0)
    resized = stretch(rect)
    assert resized.area() == 20.0
    assert rect.area() == 6.0
    assert Circle(1.0).area() == pytest.approx(3.141592653589793)
    with pytest.raises(ValueError):
        Rectangle(-2.0, 3.0)


def test_11_7_isp_devices():
    old = OldPrinter()
    mfp = MultiFunction()
    assert run_print_job(old, "Job1") == "OldPrinter: Job1"
    assert run_print_job(mfp, "Job2") == "MFP print: Job2"
    assert mfp.scan_doc() == "MFP scanned"
    assert mfp.send_fax("123", "Hello") == "MFP fax to 123: Hello"


def test_11_8_dip_order_service():
    repo = InMemoryRepository()
    notifier = FakeNotifier()
    service = OrderService(repo, notifier)
    created = service.place("ORD-1", 120.0, "user@example.com")
    assert created.status == "paid"
    assert repo.get("ORD-1").amount == 120.0
    assert notifier.messages == [("user@example.com", "Order ORD-1 placed: 120.00")]
    with pytest.raises(ValueError):
        service.place("ORD-2", 0.0, "user@example.com")


def test_11_9_payroll_srp_ocp():
    repo = EmployeeRepository()
    payroll = Payroll(repo, PayslipFormatter(), {"dev": DeveloperSalary()})
    payroll.register("mgr", ManagerSalary())

    assert "1200.00" in payroll.run(Employee(1, "Oleh", "dev", 1000.0))
    assert "1300.00" in payroll.run(Employee(2, "Ira", "mgr", 1000.0))
    assert "700.00" in payroll.run(Employee(3, "Max", "qa", 700.0))
    assert repo.get(1).name == "Oleh"


def test_11_10_registration_solid():
    repo = InMemoryUserRepository()
    notifier = RegFakeNotifier()
    service = RegistrationService(
        validators=[
            EmailValidator(),
            AgeValidator(18),
            DomainAllowlistValidator({"company.ua"}),
        ],
        repo=repo,
        notifier=notifier,
    )
    service.register(User("alex@company.ua", 22))
    assert repo.exists("alex@company.ua")
    assert notifier.sent == [("alex@company.ua", "Registration complete")]
    with pytest.raises(RegistrationError):
        service.register(User("alex@other.com", 22))
    with pytest.raises(RegistrationError):
        service.register(User("young@company.ua", 17))