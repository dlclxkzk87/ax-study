"""합성 신청 목록에서 대기 중인 신청의 ID를 입력 순서대로 추출한다."""

cases = [
    ([{"id": 1, "status": "approved"}, {"id": 2, "status": "pending"}], [2]),
    (
        [
            {"id": 8, "status": "pending"},
            {"id": 3, "status": "approved"},
            {"id": 5, "status": "pending"},
        ],
        [8, 5],
    ),
    ([{"id": 4, "status": "approved"}], []),
]

for rows, expected_ids in cases:
    pending_ids = [row["id"] for row in rows if row["status"] == "pending"]
    assert pending_ids == expected_ids, (pending_ids, expected_ids)
    print(pending_ids)
