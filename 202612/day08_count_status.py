"""합성 신청 목록에서 지정한 상태의 신청 건수를 센다."""
def count_status(rows: list[dict], status: str) -> int:
    return sum(row["status"] == status for row in rows)


if __name__ == "__main__":
    approved_count = count_status([{"status": "approved"}], "approved")
    assert approved_count == 1
    print(approved_count)

    empty_count = count_status([], "approved")
    assert empty_count == 0
    print(empty_count)
