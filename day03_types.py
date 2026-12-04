import csv

# CSV 파일에서 데이터를 읽어와 타입 변환을 처리하는 예제
# 신청 번호 10을 숫자 10으로 들고 있을 때와 글자 "10"으로 들고 있을 때의 차이

row = {"id": 10, "status": "pending"} # 가상의 신청 건(딕셔너리)
csv_lines = ["id,status", "10,pending"]  # csv 데이터 
read_row = next(csv.DictReader(csv_lines))

print("조회에 사용한 키:", type("id").__name__, repr("id"))
# type(값).__name__ : 값의 타입 이름을 문자열로 반환
# repr(값) : 값의 표현을 문자열로 반환
print("생성 시 ID 값:", type(row["id"]).__name__, repr(row["id"])) 
# 코드에서는 숫자 10으로 가져옴
print("CSV에서 읽은 ID 값:", type(read_row["id"]).__name__, repr(read_row["id"]))
# csv에서는 글자 "10"으로 가져옴

# 조회에 사용한 키: str 'id'
# 생성 시 ID 값: int 10
# CSV에서 읽은 ID 값: str '10'

read_row["id"] = str(int(read_row["id"]) + 20)
# CSV에서 읽은 ID 값은 문자열이므로 int로 변환 후 20을 더하고 다시 str로 변환
print("변경 후 ID 값:", type(read_row["id"]).__name__, repr(read_row["id"]))
# 변경 후 ID 값: str '30' 

