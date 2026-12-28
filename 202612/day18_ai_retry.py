# 2026.12.18
# AI 오류 응답 처리 및 재시도 정책(Retry Policy)

# 12월 17일에 구현한 응답 검증 함수를 가져옵니다.
from day17_ai_error_handling import check_response


"""
재시도(Retry)
작업이 실패했을 때 해당 작업을 다시 수행하는 방식입니다.

Attempt : 최초 요청을 포함한 전체 시도 횟수
Retry   : 최초 요청 실패 이후 추가 요청 횟수

MAX_ATTEMPTS = 3 : 최초 요청 1회 + 재시도 2회
MAX_RETRIES = 3  : 최초 요청 1회 + 재시도 3회

재시도 횟수를 제한하는 이유
1. 무한 반복 방지
2. API 호출 비용 절감
3. 서버 부하 방지
4. 사용자 대기시간 제한

오류 유형
PARSE_ERROR   : JSON 문법 오류
SCHEMA_ERROR  : 데이터 구조 및 자료형 오류
DOMAIN_ERROR  : 도메인 제약 조건 위반
DATA_MISMATCH : 실제 원본 데이터와 불일치
OK            : 모든 검증 통과
"""


# 최초 요청을 포함한 최대 시도 횟수
MAX_ATTEMPTS = 3


def request_with_retry(responses):

    # 슬라이싱을 이용하여 최대 3개의 응답만 검사합니다.
    # enumerate()를 이용하여 시도 횟수와 응답을 가져옵니다.
    for attempt, response in enumerate(
        responses[:MAX_ATTEMPTS], start=1
    ):

        # AI 응답 검증
        result = check_response(response)

        print(f"{attempt}회차 | {result}")

        # 정상 응답을 받으면 즉시 함수를 종료합니다.
        # 남은 응답은 검사하지 않습니다.
        if result == "OK":
            return "SUCCESS"

    # 정상 응답 없이 반복문이 끝나면 실패를 반환합니다.
    # 빈 리스트가 들어온 경우에도 실행됩니다.
    return "FAILED"


if __name__ == "__main__":

    # 실제 AI 호출을 대신하는 모의 응답(Mock Response)
    test_cases = {
        "A": [
            '{"approved_count": 5}',
            '{"approved_count": -1}',
            '{"approved_count": 7}',
        ],

        "B": [
            '{"approved_count": 5,}',
            '{"approved_count": "5"}',
            '{"approved_count": 5}',
        ],

        "C": [
            '{"approved_count": -1}',
            '{"approved_count": 7}',
            '{"approved_count": true}',
            '{"approved_count": 5}',
        ],

        "D": [
            '{"approved_count": False}',
            '{"approved_count": 5}',
            '{"approved_count": 100}',
        ],

        "E": [],
    }

    # 딕셔너리의 키와 값을 함께 가져옵니다.
    for case, responses in test_cases.items():

        print(f"\n[사례 {case}]")

        final_result = request_with_retry(responses)

        print(f"최종 결과: {final_result}")