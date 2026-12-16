"""각 사례의 예상 판정을 먼저 작성하고 12월 10일 검증기와 대조한다."""

from collections import Counter

from day10_data_quality import error_reasons

# (사례, 신청 ID, 상태, 예상 통과 여부)
# 마지막 칸의 None 세 개를 자신의 예측(True 또는 False)으로 바꾸세요.
cases = [
    ("A", 11, "approved", True),
    ("B", "", "approved", False),
    ("C", 13, "unknown", False),
]


def main():
    if any(expected is None for _, _, _, expected in cases):
        print("먼저 A, B, C의 마지막 칸에 각각 True 또는 False를 입력하세요.")
        return

    id_counts = Counter(request_id for _, request_id, _, _ in cases if request_id != "")
    for label, request_id, status, expected in cases:
        reasons = error_reasons(request_id, status, id_counts)
        actual = len(reasons) == 0
        result = "일치" if expected == actual else "불일치"
        print(f"{label} | 예상 {expected} | 실제 {actual} | {result} | 사유 {reasons}")


if __name__ == "__main__":
    main()