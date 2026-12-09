import csv
from day08_count_status import count_status

with open("requests.csv", "r", encoding="utf-8", newline="") as source:
    reader = csv.DictReader(source)
    rows = list(reader)

print("전체 신청 수:", len(rows))
print("첫 번째 신청:", rows[0])


# 1. approved.csv를 쓰기 모드 "w"로 열고, encoding="utf-8"과 newline=""를 지정하세요.
# 2. csv.DictWriter에 원본 열 순서 ["id", "status"]를 지정하고, 반복문에 들어가기 전에 헤더를 한 번 쓰세요.
# 3. rows를 순회하면서 row["status"]가 "approved"인 경우에만 행 전체를 저장하세요.

with open("approved.csv", "r", encoding="utf-8", newline="") as target:
    saved_rows = list(csv.DictReader(target))

expected_count = count_status(rows, "approved")
print("원본의 승인 신청 수:", expected_count)
print("approved.csv에서 읽은 행 수:", len(saved_rows))

assert len(saved_rows) == expected_count
assert saved_rows == [row for row in rows if row["status"] == "approved"]
print("검증 통과: 승인된 신청이 원본 순서대로 저장되었습니다.")     