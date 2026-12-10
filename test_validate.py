from validate import valid


def test_valid():
    approved_row = {"id": "1", "status": "approved"}
    assert valid(approved_row)
    # 방금 작성한 test_valid() 함수 안에 두 번째 사례를 직접 추가하세요. ID는 "1"로 유지하고 상태만 "bad"로 바꾼 뒤,
    # valid()가 기대한 값을 반환하는지 assert로 검사하세요.
    bad_status_row = {"id": "1", "status": "bad"}
    assert not valid(bad_status_row)