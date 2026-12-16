
import json
# source .venv/bin/activate

# 왕복 테스트(Round-trip Test)
# 1. 합성 신청 데이터 생성
request_data = {
    "id": 1,
    "status": "approved",
    "reviewed": True,
    "reason": None
}

# 2. 원본 데이터 확인
print("[A] 원본 데이터")
print(request_data)
print(type(request_data))

# 3. 직렬화(python 객체를 json 데이터(str)로 변환)
json_data = json.dumps(request_data)

print("\n[B] JSON 변환 결과")
print(json_data)
print(type(json_data))

# 4. 역직렬화(json 데이터를 python 객체(dict)로 변환)
restored_data = json.loads(json_data)

print("\n[C] Python 복원 결과")
print(restored_data)
print(type(restored_data))

# 5. 원본과 복원 데이터 비교
print("\n[D] 데이터 검증")
print(request_data == restored_data) # 두 객체의 값이 같은지 비교
print(type(restored_data["reviewed"]))
print(type(restored_data["reason"]))

#[A] 원본 데이터
#{'id': 1, 'status': 'approved', 'reviewed': True, 'reason': None}
#<class 'dict'>
#[B] JSON 변환 결과
#{"id": 1, "status": "approved", "reviewed": true, "reason": null}
#<class 'str'>
#[C] Python 복원 결과
#{'id': 1, 'status': 'approved', 'reviewed': True, 'reason': None}
#<class 'dict'>
#[D] 데이터 검증
#True               => 두 객체의 값이 같다. 메모리상에서 동일객체라는 의미는 아니다. 
#<class 'bool'>
#<class 'NoneType'>

print("\n[E] 데이터 접근 방식 비교")

print(request_data["status"])   # approved
print(restored_data["status"])  # approved

print(json_data[0])             # { 
# Json 문자열은 딕셔너리처럼 보이지만 Python에서는 일반 문자열(str)이다.
# 따라서 정수 인덱스로 개별 문자에 접근할 수 있다. 
# => Json 형식은 str이기 때문에 문자 처음인 {부터 마지막 }까지 인덱스로 접근 가능하다.

try :
    print(json_data["status"])
except TypeError as e :
    print("오류발생 : ", e)

# print(json_data["status"])      # type error


#Q1. JSON 문자열인 json_data에서 status의 값인 approved를 추출하려면 어떤 코드를 작성해야 할까요?
status = json.loads(json_data)["status"]
print("\n",status)
#Q2. Python 딕셔너리와 JSON 문자열의 차이점 및 AI 응용 시스템에서 JSON을 사용하는 이유를 한 문장으로 설명해 주세요.
# 딕셔너리는 키와 값을 담는 파이썬 객체이고, JSON 문자열은 데이터를 표현하는 텍스트형식
# AI 시스템은 서로 다른 서비스 간 구조화된 데이터를 교환할 때 JSON을 사용한다.

print("\n[F] 최종 검증")

assert isinstance(request_data, dict)
assert isinstance(json_data, str)
assert isinstance(restored_data, dict)
assert request_data == restored_data
assert json.loads(json_data)["status"] == "approved"

print("모든 검증 통과")

# keywords : dumps(), loads()