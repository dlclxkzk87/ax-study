# 2026.12.17
# JSON 파싱 오류와 스키마 위반 구분

"""
AI가 반환한 승인 건수를 검증합니다.

파싱(Parsing)은 문법에 따라 문자열을 읽고 프로그램이 다룰 수 있는 구조로
변환하는 과정입니다. json.loads()는 JSON 문자열을 Python 객체로 변환합니다.

    text = '{"approved_count": 5}'
    data = json.loads(text)         # Python 딕셔너리로 변환됩니다.
    print(data)                     # {'approved_count': 5}
    print(data["approved_count"])   # 5

다음 입력은 모두 json.loads()를 호출하는 시점에 JSONDecodeError가 발생합니다.
그 다음 줄에 있는 print()까지 도달하지 않습니다.

    {approved_count: 5}         키에 큰따옴표가 없습니다.
    {"approved_count": 5,}      마지막 값 뒤에 쉼표가 있습니다.
    {"approved_count": 5        닫는 중괄호가 없습니다.
    {'approved_count': 5}       키에 작은따옴표를 사용했습니다.
    {"approved_count": True}    JSON 논리값에 대문자를 사용했습니다.

검증 순서에 따라 다음 다섯 가지 결과 중 하나를 반환합니다.

    PARSE_ERROR     JSON 문법을 해석할 수 없습니다.
    SCHEMA_ERROR    객체 구조, 필수 키 또는 자료형이 맞지 않습니다.
    DOMAIN_ERROR    승인 건수가 0보다 작거나 전체 신청 건수보다 큽니다.
    DATA_MISMATCH   가능한 건수이지만 원본 집계와 다릅니다.
    OK              모든 검사를 통과했습니다.

오류를 구분하면 응답 형식을 고쳐야 할지, 원본 집계를 다시 확인해야 할지
판단할 수 있습니다. 이 함수는 가장 먼저 실패한 단계의 결과만 반환합니다.
"""

import json

# 12월 16일 실습과 동일한 합성 데이터의 집계값입니다.
TOTAL_COUNT = 10
ACTUAL_APPROVED_COUNT = 5


def check_response(text):
    """JSON 문자열로 받은 AI 응답을 검사하고 첫 오류 코드 또는 OK를 반환합니다."""

    # 1. JSON 문법 검증(Parsing)
    # {oops}는 문법 오류입니다. 파싱에 실패하면 검사할 객체가 만들어지지
    # 않으므로 스키마 검사는 실행되지 않습니다.
    # JSON의 true, false, null은 Python의 True, False, None으로 변환됩니다.
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return "PARSE_ERROR"

    # 2. 최상위 구조 검증(Schema)
    # [1, 2, 3]은 올바른 JSON 배열이므로 파싱하면 list가 됩니다.
    # 이 실습에서는 최상위 객체로 dict를 요구하므로 여기서 실패합니다.
    if not isinstance(data, dict):
        return "SCHEMA_ERROR"

    # 3. 필수 키 검증
    # {"count": 5}에는 approved_count 키가 없습니다.
    # 이 검사를 생략하고 아래에서 data["approved_count"]에 접근하면
    # KeyError가 발생합니다. 위의 except는 JSONDecodeError만 처리합니다.
    if "approved_count" not in data:
        return "SCHEMA_ERROR"

    # 4. 자료형 검증
    # 같은 단어라도 JSON에서 따옴표와 대소문자에 따라 결과가 달라집니다.
    # {"approved_count": False}    1단계에서 PARSE_ERROR가 발생합니다.
    # {"approved_count": false}    파싱 후 bool이므로 여기서 실패합니다.
    # {"approved_count": "false"}  파싱 후 str이므로 여기서 실패합니다.
    # "many", "5", "-1"도 문자열이므로 범위를 검사하기 전에 걸러집니다.
    #
    # Python에서 bool은 int를 상속하므로 isinstance(True, int)는 True입니다.
    # 승인 건수에 논리값이 들어오지 않도록 자료형이 정확히 int인지 확인합니다.
    approved_count = data["approved_count"]
    if type(approved_count) is not int:
        return "SCHEMA_ERROR"

    # 5. 도메인 제약 조건 검증(Domain Constraint)
    # 승인 건수가 업무상 가능한 값인지 확인합니다. 0건과 10건도 가능합니다.
    # -1과 100은 모두 정수이므로 4단계까지는 통과합니다.
    # 4단계까지만 구현했던 기본 예제에서는 둘 다 OK였지만,
    # 범위 검사를 추가한 현재 함수에서는 둘 다 DOMAIN_ERROR입니다.
    if not 0 <= approved_count <= TOTAL_COUNT:
        return "DOMAIN_ERROR"

    # 6. 원본 데이터 대조
    # 7건은 전체 10건 중 가능한 값이지만 실제 승인 5건과 다릅니다.
    # 0건과 10건도 이 예제의 원본 집계와 다르므로 같은 결과가 나옵니다.
    #
    # 검증 순서를 바꾸면 어떻게 될까요?
    # -1을 먼저 원본과 비교하면 -1 != 5가 True이므로 DATA_MISMATCH를
    # 반환하고 함수가 종료됩니다. 범위 위반을 정확히 분류하려면
    # 5단계에서 가능한 값인지 확인한 뒤 6단계에서 원본과 대조해야 합니다.
    if approved_count != ACTUAL_APPROVED_COUNT:
        return "DATA_MISMATCH"

    return "OK"


# 다른 파일에서 check_response를 가져올 때는 아래 예제 출력을 실행하지 않습니다.
if __name__ == "__main__":
    test_cases = [
        '{"approved_count": 5}',
        '{"approved_count": "5"}',
        '{"approved_count": 5,}',
        '{"approved_count": true}',
        '{"approved_count": null}',
        '{"count": 5}',
        '[1, 2, 3]',
        '{"approved_count": -1}',
        '{"approved_count": 100}',
        '{"approved_count": True}',
        '{"approved_count": 7}',
    ]

    # enumerate()는 순번과 입력값을 함께 꺼냅니다. start=1로 1번부터 표시합니다.
    for index, text in enumerate(test_cases, start=1):
        result = check_response(text)
        print(f"{index} | {text} | {result}")

# 예상 출력
# 1 | {"approved_count": 5} | OK
# 2 | {"approved_count": "5"} | SCHEMA_ERROR
# 3 | {"approved_count": 5,} | PARSE_ERROR
# 4 | {"approved_count": true} | SCHEMA_ERROR
# 5 | {"approved_count": null} | SCHEMA_ERROR
# 6 | {"count": 5} | SCHEMA_ERROR
# 7 | [1, 2, 3] | SCHEMA_ERROR
# 8 | {"approved_count": -1} | DOMAIN_ERROR
# 9 | {"approved_count": 100} | DOMAIN_ERROR
# 10 | {"approved_count": True} | PARSE_ERROR
# 11 | {"approved_count": 7} | DATA_MISMATCH
