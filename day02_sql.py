import sqlite3

# 1. 메모리 기반 데이터베이스 연결
conn = sqlite3.connect(":memory:")

# 2. Cursor 객체 생성
cursor = conn.cursor()

# 3. 테이블 생성
cursor.execute("""
    CREATE TABLE requests (
        id INTEGER PRIMARY KEY,
        status TEXT NOT NULL
    )
""")

# 4. 합성 데이터 준비
data = [
    (1, "approved"),
    (2, "pending"),
    (3, "approved")
]

# 5. 데이터 삽입
cursor.executemany(
    "INSERT INTO requests VALUES (?, ?)",
    data
)

# 6. 승인 건수 조회
cursor.execute("""
    SELECT COUNT(*)
    FROM requests
    WHERE status = 'approved'
""")

print("승인 건수:", cursor.fetchone()[0])

# 7. 상태별 건수 조회
cursor.execute("""
    SELECT status, COUNT(*)
    FROM requests
    GROUP BY status
    ORDER BY status
""")

print("상태별 건수:", cursor.fetchall())

# 8. 연결 종료
conn.close()