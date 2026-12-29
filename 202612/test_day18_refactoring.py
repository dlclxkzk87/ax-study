# 2026.12.18
# 리팩터링 및 예외 테스트

import pytest

from day15_dataclass import Request
from day16_exceptions import InvalidStatus, change, update_status


# 잘못된 신청 상태 입력 시 예외 발생 여부 검증
def test_invalid_status():
    with pytest.raises(InvalidStatus):
        change("bad")
        
def test_1():
    with pytest.raises(InvalidStatus):
        change("unknown")
        
def test_2():
    with pytest.raises(InvalidStatus):
        change("approved")
        
def test_3():
    with pytest.raises(ValueError):
        change("unknown")
        
def test_4():
    with pytest.raises(TypeError):
        change("unknown")
        
def test_5():
    r = Request(1)
    result = update_status(r, "approved")
    assert result == "approved"

def test_6():
    r = Request(1)
    update_status(r, "approved")
    with pytest.raises(InvalidStatus):
        update_status(r, "unknown")
    assert r.status == "approved"

# 1. 정상적인 신청 상태 반환 검증
def test_change_valid():
    for status in ("approved", "pending", "rejected"):
        assert change(status) == status

# 2. 허용되지 않은 상태값 예외 검증
def test_change_invalid():
    with pytest.raises(InvalidStatus):
        change("unknown")

# 3. 빈 문자열 입력 예외 검증
def test_change_empty():
    with pytest.raises(InvalidStatus):
        change("")

# 4. 신청 객체의 정상적인 상태 변경 검증
def test_update_status_valid():
    request = Request(1)
    for status in ("approved", "pending", "rejected"):
        update_status(request, status)
        assert request.status == status

# 5. 잘못된 입력 이후 기존 상태 보존 검증
def test_update_status_invalid():
    request = Request(1)
    update_status(request, "rejected")
    with pytest.raises(InvalidStatus):
        update_status(request, "unknown")
    assert request.status == "rejected"
