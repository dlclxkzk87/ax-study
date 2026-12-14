from day14_oop import Request

# test1 : test_approve()는 승인 메서드 정상 동작
# test2 : test_reject()는 거절 메서드 정상 동작
# test3 : test_independent()는 한 객체를 승인해도 다른 객체는 pending 상태 유지


def test_approve():
    r = Request(1, "pending")
    r.approve()
    assert r.status == "approved"

def test_reject():
    r = Request(2, "pending")
    r.reject()
    assert r.status == "rejected"

def test_independent():
    r1 = Request(1, "pending")
    r2 = Request(2, "pending")
    r1.approve()
    
    assert r1.status == "approved"
    assert r2.status == "pending"

# python -m pytest -q test_day14_oop.py