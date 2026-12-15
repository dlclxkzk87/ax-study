import json

# 1. 합성 신청 데이터
rows = [
    {"id": 1, "status": "approved"},
    {"id": 2, "status": "pending"},
    {"id": 3, "status": "approved"}
]

# 2. 실제 승인 건수 계산
# sum() : 승인 조건을 충족하는 행의 수 계산
actual_count = sum(
    row["status"] == "approved"
    for row in rows
)

# 3. AI 모의 응답
responses = {
    "A": '{"approved_count": 2, "summary": "승인 2건"}',
    "B": '{"approved_count": "2", "summary": "승인 2건"}',
    "C": '{"approved_count": 3, "summary": "승인 3건"}',
    "D": '{"approved_count": 2, "summary": 123}',
    "E": '{"approved_count": true, "summary": "승인 2건"}',
    "F": '{"approved_count": 2, "summary": "승인 10건"}'
}

# 4. AI 응답 검증
for name, raw in responses.items():                 # items() : 응답 이름과 JSON 문자열을 함께 반환 

    data = json.loads(raw)                          # loads() : JSON 문자열을 Pyhon 객체로 변환

    # 스키마 검증                                    # 스키마 : 데이터가 준수해야하는 구조와 규칙
    schema_ok = (
        type(data.get("approved_count")) is int     # data.get() : 해당 키의 값 추출, 키가 없으면 None 반환
                                                    # type() is int : type이 정수인지 검사
        and isinstance(data.get("summary"), str)    # isinstance( , str) : 문자열 자료형인지 검사
    )

    # 수치검증
    count_ok = (                                    # 스키마 검증 실패 시 and 다음 조건 실행하지 않음 
        schema_ok
        and data["approved_count"] == actual_count
    )
    
    # 실제 승인 건수를 기반으로 만든 기준 문장 
    expected_summary = f"승인 {actual_count}건"
    
    # 요약 내용 검증
    summary_ok = schema_ok and data["summary"] == expected_summary
    
    # 최종 검증 결과
    final_ok = schema_ok and count_ok and summary_ok

    print(f"\n응답 {name}")
    print("자료형 : ", type(data["approved_count"]))
    print("스키마 검증 :", schema_ok)
    print("수치 검증 :", count_ok)
    print("요약 내용 검증 : ", summary_ok)
    print("최종 검증 : ", final_ok)

# Q3. 스키마 검증과 수치 검증을 별도로 수행하는 이유는 무엇일까요?
# 스키마 검증은 필드에 데이터의 유무 및 자료형의 적합성을 확인하는 것이고
# 수치 검증은 실제 값의 허용범위 및 실제 값의 일치 여부를 확인하는 것이다.

# F는 approved_count가 실제 승인 건수와 같아서 수치 검증을 통과한다.
# 요약 내용 검증에서는 "승인 10건"이 기준 문장 "승인 2건"과 달라 실패한다.

# Q1. JSON의 true와 "true"를 각각 Python 객체로 변환하면 어떤 자료형이 되는가요?
# true는 bool, "true"은 str
# Q2. 스키마 검증과 승인 건수 검증을 모두 통과하더라도 AI 응답이 부정확할 수 있는 이유는 무엇인가요?
# 요약 문장과 실제 데이터가 일치하는지 검증하지 않아서
# Q3. 승인 건수를 정확하게 계산하는 작업은 Python과 LLM 중 어느 쪽에 맡기는 것이 적합한가요?
# Python이 수치계산에 적합하다.
