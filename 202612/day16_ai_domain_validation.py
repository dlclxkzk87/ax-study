# ------------------------------------------------
# Python에서 bool은 int를 상속받는다.
# value = 3
# print(isinstance(value, int))
# print(isinstance(True, int))
# print(type(value) is int)

# value = "hello"
# result = type(value) is int and value >= 0
# print(result)
# ------------------------------------------------
import json

def validate_count(value, total):
    return type(value) is int and 0 <= value <= total
# 뒤에 있는 연산을 안전하게 실해아기 위한 조건을 앞에 배치

total = 10
test_cases = [
    '{"approved_count": 3}',
    '{"approved_count": -1}',
    '{"approved_count": 0}',
    '{"approved_count": 11}',
    '{"approved_count": true}',
    '{"approved_count": "3"}',
    '{"approved_count": 10}',
    '{"approved_count": null}',
]

for text in test_cases:
    data = json.loads(text)
    count = data["approved_count"]
    result = validate_count(count, total)

    print(
        f"값: {count!r} | "                         # !r : repr()을 적용하여 객체의 표현을 출력한다. 
        f"자료형: {type(count).__name__} | "        # __name__ : 자료형의 이름만 추출한다. 
        f"검증 결과: {result}"
    )

print("\n[단락 평가 실험]")

value = "3"
print("실험 1")
result = type(value) is int and 0 <= value <= 10
print(result)
print("실험 2")
try:
    result = 0 <= value <= 10 and type(value) is int
    print(result)
except TypeError as e:
    print("오류 발생:", e)

print("\n[독립 실습 - 의미 검증]")
"""
1. 기존에 작성한 validate_count() 함수를 재사용하세요.
2. 기존 함수의 내용을 그대로 복사하지 마세요.
3. AI가 반환한 값과 실제 승인 건수가 일치하는지 검사하세요.
4. 모든 검증 조건을 충족하면 True를 반환하세요.
5. 하나라도 충족하지 못하면 False를 반환하세요.
6. 잘못된 자료형이 들어와도 프로그램이 중단되지 않아야 합니다.
"""
def validate_ai_result(value, total, actual_count):
    if type(total) is not int or type(actual_count) is not int:
        return False
    if not validate_count(value, total):
        return False
    return value == actual_count

total = 10
actual_count = 5

test_values = [
    5,
    7,
    -1,
    11,
    True,
    "5",
    None,
    0,
    10,
]

for value in test_values:
    result = validate_ai_result(
        value, total, actual_count
    )
    print(f"입력값: {value!r} | 검증 결과: {result}")

print("\n[자동 검증 테스트]")

# 정상 데이터
assert validate_ai_result(5, 10, 5) is True

# 원본 데이터 불일치
assert validate_ai_result(7, 10, 5) is False

# 도메인 제약 조건 위반
assert validate_ai_result(-1, 10, 5) is False
assert validate_ai_result(11, 10, 5) is False

# 잘못된 자료형
assert validate_ai_result(True, 10, 5) is False
assert validate_ai_result("5", 10, 5) is False
assert validate_ai_result(None, 10, 5) is False

# 경계값 검증
assert validate_ai_result(0, 10, 0) is True
assert validate_ai_result(10, 10, 10) is True

# 추가 방어 로직 검증
assert validate_ai_result(5, "10", 5) is False
assert validate_ai_result(5, 10, "5") is False
assert validate_ai_result(5, None, 5) is False

# Boolean과 정수의 동등성 문제 검증
assert validate_ai_result(True, 10, 1) is False
assert validate_ai_result(1, 10, True) is False

print("전체 14개 테스트 검증 통과!")
