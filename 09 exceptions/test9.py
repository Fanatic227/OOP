import pytest

from bank import Account, AccountClosedError, BankError, InsufficientFundsError
from config_loader import ConfigError, load_port
from contracts import ContractError, isqrt, Stack
from database import Database
from interval import Interval, InvariantError
from resource import opened, Resource
from result import parse_int, ResultError, safe_div
from retry import RetryError, retry
from service import BatchError, process_all, Repository, UserNotFoundError, UserService
from validation import collect_errors, validate_user, ValidationError


def test_9_1_bank_errors():
    acc = Account("ACC-1", 100.0)
    assert acc.deposit(50.0) == 150.0
    with pytest.raises(BankError) as exc_info:
        acc.withdraw(200.0)
    assert isinstance(exc_info.value, InsufficientFundsError)
    assert exc_info.value.balance == 150.0 and exc_info.value.needed == 200.0
    acc.close()
    with pytest.raises(BankError) as closed_info:
        acc.deposit(10.0)
    assert isinstance(closed_info.value, AccountClosedError)


def test_9_2_validation():
    with pytest.raises(ValidationError) as first_err:
        validate_user({"name": "", "age": -5, "email": "no-at"})
    assert first_err.value.field == "name"
    errs = collect_errors({"name": "Ok", "age": 200, "email": "bad"})
    assert [e.field for e in errs] == ["age", "email"]
    validate_user({"name": "Ivan", "age": 0, "email": "ivan@example.com"})


def test_9_3_config_port():
    assert load_port({"port": 8080}) == 8080
    with pytest.raises(ConfigError) as missing_err:
        load_port({})
    assert isinstance(missing_err.value.__cause__, KeyError)
    with pytest.raises(ConfigError) as bad_type_err:
        load_port({"port": "abc"})
    assert isinstance(bad_type_err.value.__cause__, ValueError)
    with pytest.raises(ConfigError) as range_err:
        load_port({"port": 70000})
    assert range_err.value.key == "port"


def test_9_4_retry():
    calls = 0

    def flaky() -> str:
        nonlocal calls
        calls += 1
        if calls < 3:
            raise ValueError(f"fail #{calls}")
        return "ok"

    assert retry(flaky, attempts=3, exceptions=(ValueError,)) == "ok"
    with pytest.raises(RetryError) as retry_err:
        retry(lambda: (_ for _ in ()).throw(RuntimeError("boom")), attempts=2, exceptions=(RuntimeError,))
    assert len(retry_err.value.errors) == 2


def test_9_5_transaction():
    db = Database({"x": 1})
    with pytest.raises(RuntimeError):
        with db.transaction() as tx:
            tx["x"] = 999
            tx["y"] = 2
            raise RuntimeError("abort")
    assert db.data == {"x": 1}
    with db.transaction() as tx:
        tx["x"] = 5
    assert db.data == {"x": 5}


def test_9_6_resources():
    log: list[str] = []
    with pytest.raises(ValueError):
        with Resource("R1", log):
            with opened("O2", log):
                raise ValueError("boom")
    assert log == ["enter:R1", "open:O2", "close:O2", "exit:R1"]


def test_9_7_contracts():
    assert isqrt(0) == 0 and isqrt(15) == 3 and isqrt(16) == 4
    with pytest.raises(ContractError):
        isqrt(-1)
    st = Stack()
    with pytest.raises(ContractError):
        st.pop()
    st.push("item")
    assert st.pop() == "item"


def test_9_8_interval():
    iv = Interval(2, 5)
    iv.shift(3)
    assert (iv.lo, iv.hi) == (5.0, 8.0)
    with pytest.raises(InvariantError):
        iv.set_lo(10)
    assert (iv.lo, iv.hi) == (5.0, 8.0)
    with pytest.raises(InvariantError):
        Interval(10, 2)


def test_9_9_result():
    res = safe_div(10, 2).map(lambda x: x + 1)
    assert res.is_ok() and res.unwrap() == 6.0
    bad = safe_div(10, 0)
    assert not bad.is_ok() and bad.unwrap_or(-1.0) == -1.0
    assert parse_int(" 42 ").unwrap() == 42
    assert not parse_int("nope").is_ok()
    with pytest.raises(ResultError):
        bad.unwrap()


def test_9_10_service_and_batch():
    svc = UserService(Repository({1: "Alice"}))
    assert svc.get_user(1) == "Alice"
    with pytest.raises(UserNotFoundError) as u_err:
        svc.get_user(99)
    assert u_err.value.user_id == 99 and u_err.value.__cause__ is not None

    with pytest.raises(BatchError) as b_err:
        process_all(["1", "x", "3", "y"], lambda s: int(s))
    assert len(b_err.value.errors) == 2