def valid(row: dict) -> bool:
    id_text = str(row.get("id", "")) # id 키가 없으면 빈 문자열을 반환 
    status = row.get("status")

    return (
        id_text.isdecimal()
        and int(id_text) > 0
        and status in {"approved", "pending", "rejected"}
    ) # 단락 평가 


if __name__ == "__main__":
    first_row = {"id": "1", "status": "approved"}
    # 1. 빈 ID — first_row와 같은 승인 상태를 유지하고, ID만 빈 문자열로 바꾸세요.
    second_row = {"id": "", "status": "approved"}
    # 2. 잘못된 상태 — ID는 "1"을 유지하고, 상태만 허용 목록에 없는 값으로 바꾸세요.
    third_row = {"id": "1", "status": "invalid"}
    # print(valid(first_row))
    # print(valid(second_row))
    # print(valid(third_row))
    
    assert valid(first_row)
    assert not valid(second_row)
    assert not valid(third_row)