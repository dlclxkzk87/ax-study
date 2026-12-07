# csv.DictReader로 파일을 읽고 데이터 행을 리스트에 담습니다. 첫 줄 id,status는 열 이름으로 사용되므로 데이터 행 수에서 자동으로 제외됩니다.
#전체 행 수와 고유 ID 수를 각각 출력합니다. 고유 ID 수는 각 행의 id 값을 집합(set)에 모은 뒤 len()으로 구할 수 있습니다.
#assert로 전체 행 수가 10인지, 고유 ID 수가 전체 행 수와 같은지 검사합니다. 두 검사를 통과하면 검증 통과를 출력하세요.

import csv

with open("requests.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    rows = list(reader) 
    
total_rows = len(rows)
unique_ids = len(set(row["id"] for row in rows))

print(f"전체 행 수: {total_rows}")
print(f"고유 ID 수: {unique_ids}")

assert total_rows == 10, f"전체 행 수가 10이 아닙니다: {total_rows}"
assert unique_ids == 10, f"고유 ID 수가 10이 아닙니다: {unique_ids}"

print("검증 통과!")