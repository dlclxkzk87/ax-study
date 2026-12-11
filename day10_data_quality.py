"""12월 10일 데이터·AI 실습: 합성 신청 데이터의 오류 사유 기록."""

from collections import Counter

ROWS = [
    (7, "pending"),
    (7, "approved"),
    ("", "approved"),
    (8, "approvd"),
    (7, "pending"),
    (7, "approved"),
]
ALLOWED_STATUSES = {"pending", "approved", "rejected"}

def error_reasons(request_id, status, id_counts):
    reasons = []    
    # TODO 1: ID가 빈 문자열이면 reasons에 "ID 누락"을 추가하세요.
    if status not in ALLOWED_STATUSES:
        reasons.append("허용되지 않은 상태")
    # TODO 3: 비어 있지 않은 ID가 여러 번 등장하면 "ID 중복"을 추가하세요.
    if request_id == "":
        reasons.append("ID 누락")
    
    # TODO 3 실습 — return reasons 위에 독립된 if문을 작성하세요. 조건은 ID가 빈 문자열이면서 누락된 경우를 제외하고, 
    # 해당 ID의 등장 횟수가 1보다 큰 경우입니다. 
    # 등장 횟수는 id_counts.get(request_id, 0)으로 읽고, 조건이 참이면 "ID 중복"을 reasons에 추가하세요.
    if request_id != "" and id_counts.get(request_id, 0) > 1:
        reasons.append("ID 중복")
    return reasons


def main():
    print("정방향:", dict(ROWS))
    print("역방향:", dict(reversed(ROWS)))
    id_counts = Counter(request_id for request_id, _ in ROWS if request_id != "")
    print("비어 있지 않은 ID별 등장 횟수:", dict(id_counts))

    # 각 행을 원본 순서로 검사하고, 오류를 나중에 찾을 수 있게 행 번호를 남깁니다.
    for number, (request_id, status) in enumerate(ROWS, start=1):
        reasons = error_reasons(request_id, status, id_counts)
        print(f"{number}행 {request_id!r}, {status!r} | 오류 사유: {reasons}")

    assert error_reasons("", "approved", id_counts) == ["ID 누락"], "TODO 1 확인"
    assert error_reasons(8, "approvd", id_counts) == ["허용되지 않은 상태"], "TODO 2 확인"
    assert error_reasons(7, "pending", id_counts) == ["ID 중복"], "TODO 3 확인"
    assert error_reasons(9, "approved", {9: 1}) == [], "정상 행 확인"
    print("검증 통과")


if __name__ == "__main__":
    main()


