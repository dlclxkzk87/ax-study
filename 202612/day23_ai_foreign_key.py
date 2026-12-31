"""2026.12.23 | 데이터·AI 신기술 | 신청과 메모의 참조 무결성

학습 목표 | 메모 한 건을 처리하는 함수와 여러 건을 차례로 처리하는 반복문의 역할 구분
실행 환경 | Python 표준 라이브러리와 합성 데이터 사용, 연결 종료 시 메모리 DB 소멸
"""

import sqlite3


def save_note(db, note_id: int, request_id: int, body: str) -> str:
    """메모 한 건의 INSERT 결과를 호출한 곳에 문자열로 반환"""
    try:
        # 세 개의 ?에 메모 번호, 신청 번호, 메모 내용을 순서대로 전달
        db.execute(
            "INSERT INTO notes (id, request_id, body) VALUES (?, ?, ?)",
            (note_id, request_id, body),
        )
        # INSERT 성공 시에만 아래 반환문 실행
        return "OK"
    except sqlite3.IntegrityError:
        # 기본키 중복 또는 외래키 위반 시 return "OK"를 건너뛰고 예외 처리
        # SQLite 예외는 IntegrityError, 함수의 반환값은 문자열 "ERROR"
        return "ERROR"


def main() -> None:
    db = sqlite3.connect(":memory:")
    try:
        # 데이터 입력 전 현재 SQLite 연결에서 외래키 검사 활성화
        db.execute("PRAGMA foreign_keys = ON")

        # 부모 테이블 | 신청 한 건을 식별하는 기본키(PK)로 requests.id 지정
        db.execute("CREATE TABLE requests (id INTEGER PRIMARY KEY, status TEXT NOT NULL)")

        # 자식 테이블 | 메모 번호는 notes.id, 신청 번호는 notes.request_id
        # 한 신청에 여러 메모를 연결할 수 있도록 외래키(FK) request_id의 중복 허용
        # NOT NULL로 신청 번호 누락 방지, 외래키 제약으로 존재하지 않는 신청 참조 방지
        db.execute("""
            CREATE TABLE notes (
                id INTEGER PRIMARY KEY,
                request_id INTEGER NOT NULL,
                body TEXT NOT NULL,
                FOREIGN KEY (request_id) REFERENCES requests(id)
            )
        """)
        db.executemany(
            "INSERT INTO requests (id, status) VALUES (?, ?)",
            [(1, "approved"), (2, "pending"), (3, "approved")],
        )

        # 각 튜플의 순서 | 출력용 구분자, 메모 번호, 신청 번호, 메모 내용
        cases = [
            ("A", 21, 1, "서류 확인"),  # 메모 21 추가
            ("B", 22, 1, "승인 안내"),  # 신청 1에 다른 메모 추가 가능
            ("C", 21, 2, "보완 요청"),  # A에서 사용한 기본키 21 중복
            ("D", 23, 99, "검토 중"),   # 부모 신청 99가 없어 추가 실패
            ("E", 23, 3, "입실 안내"),  # D가 실패해 메모 번호 23은 여전히 사용 가능
        ]

        # return으로 현재 save_note() 호출 종료 후 반복문에서 결과 출력 및 다음 건 처리
        # 예외 미처리 시 C에서 실행 중단, 이후 D와 E 및 최종 집계 미실행
        for label, note_id, request_id, body in cases:
            result = save_note(db, note_id, request_id, body)
            print(label, result)

        # 오답 복습 | len(cases)는 메모 저장 시도 횟수인 5건
        # COUNT(*)는 실제 저장에 성공한 A, B, E의 총 3건을 집계
        # fetchone()의 반환값은 튜플 (3,), row[0]은 정수 3
        row = db.execute("SELECT COUNT(*) FROM notes").fetchone()
        print("F", row)
    finally:
        db.close()


if __name__ == "__main__":
    main()


# 예상 출력
# A OK
# B OK
# C ERROR
# D ERROR
# E OK
# F (3,)
