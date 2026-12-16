from dataclasses import asdict
from day15_dataclass import Request


def test_default():
    request = Request(1)
    assert request.status == "pending"


def test_asdict():
    request = Request(2, status="approved")
    assert asdict(request) == {"id": 2, "status": "approved"}


def test_approve():
    request = Request(3)
    request.approve()
    assert request.status == "approved"


def test_reject():
    request = Request(4)
    request.reject()
    assert request.status == "rejected"


def test_equality():
    first = Request(5, status="pending")
    second = Request(5, status="pending")
    assert first == second
    assert first is not second