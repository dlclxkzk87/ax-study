import sqlite3

# 합성 신청 데이터
rows = [
    (1, "pending"),
    (2, "approved"),
    (3, "pending"),
    (4, "rejected")
]

# 메모리에 임시 데이터베이스 생성
db = sqlite3.connect(":memory:")

# SQL 한 번 실행
db.execute(
    "CREATE TABLE requests (id INTEGER PRIMARY KEY, status TEXT NOT NULL)"
)

# 데이터 삽입(SQL 반복 실행)
db.executemany(
    "INSERT INTO requests VALUES (?, ?)",
    rows
)

# SQL 조건 검색 및 집계
sql = "SELECT COUNT(*) FROM requests WHERE status = ?"

row = db.execute(sql, ("pending",)).fetchone()      # fetchone() : 조회 결과에서 한 행 출력 
# print("pending") -> str
# print("pending",) -> tuple => ,는 튜플을 만드는 구조
# => 필요한 매개변수(?) 가 하나이기 때문에

# print("A", row)         # A (2,) -> 조회 결과의 한 행을 튜플로 반환함 / 매개변수 7개로 인식 
# print("B", row[0])      # B 2   -> 튜플의 첫 번재 요소 반환 / 매개변수 1개로 인식

def count_by_status(db, status:str) -> int:
    sql = "SELECT COUNT(*) FROM requests WHERE status = ?"
    row = db.execute(sql, (status,)).fetchone()
    # cancelled를 status(str)로 조회 시 None 반환 
    # cancelled를 status,(튜플)로 조회 시 0 반환 
    return row[0]

print("A", count_by_status(db, "approved"))     # A 1
print("B", count_by_status(db, "pending"))      # B 2
print("C", count_by_status(db, "rejected"))     # C 1
print("D", count_by_status(db, "cancelled"))    # D 0

db.close()


# 가상 운영 매뉴얼
manual = {
    1: "이용 기간 연장은 만료 전에 신청합니다.",
    2: "반출할 자료는 심사를 거칩니다.",
    3: "연장 신청 결과는 이메일로 안내합니다."
}

def find_sections(keyword):
    matches = []

    for number, text in manual.items():         # manual.items() : 딕셔너리의 키,값 추출 
        if keyword in text:
            matches.append(number)              # append() : 리스트에 요소 추가 
    return matches

# print("C", find_sections("연장"))       # C [1, 3] -> 리스트 
# print("D", find_sections("더 오래"))    # D []