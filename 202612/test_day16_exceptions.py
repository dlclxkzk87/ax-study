"""
2026.12.16 코딩·프로젝트

학습 주제
- 사용자 정의 예외 클래스
- 입력값 검증
- 예외 발생 및 처리
- 반복문을 통한 개별 데이터 오류 처리
"""


# ValueError를 상속받아 신청 상태 전용 예외 클래스 정의
class InvalidStatus(ValueError):
    pass


# 신청 상태를 검증하고 유효한 상태값을 반환
def change(status: str) -> str:

    # 허용되지 않은 상태인 경우 사용자 정의 예외 발생
    if status not in {"approved", "pending", "rejected"}:
        raise InvalidStatus(status)

    # 검증을 통과한 상태값 반환
    return status


if __name__ == "__main__":

    # 정상 및 오류 상태가 포함된 합성 데이터
    statuses = [
        "approved",
        "oops",
        "pending",
        "unknown",
        "rejected"
    ]

    print("검증 시작")

    # 신청 상태를 하나씩 가져와 개별 검증
    for status in statuses:

        try:
            # 검증된 상태값을 result 변수에 저장
            result = change(status)

            # 정상적으로 검증된 상태값 출력
            print(f"정상 상태: {result}")

        except InvalidStatus as e:
            # 잘못된 상태를 출력하고 다음 데이터 검사
            print(f"잘못된 상태: {e}")

    print("검증 종료")