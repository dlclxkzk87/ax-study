rows = [
    {"id": 1, "status": "approved"},
    {"id": 2, "status": "pending"},
    {"id": 3, "status": "approved"},
    {"id": 4, "status": "rejected"},
    {"id": 5, "status": "approved"}
]

total = len(rows) # 전체 신청 건수 계산

approved = sum(
    row["status"] == "approved"
    for row in rows
)
pending = sum(
    row["status"] == "pending"
    for row in rows
)
rejected = sum(
    row["status"] == "rejected"
    for row in rows
)

approval_rate = approved / total * 100
rejection_rate = rejected / total * 100

prompt = f"""
다음 데이터 이용 신청 현황을 요약해줘.

전체 신청: {total}건
승인: {approved}건
대기: {pending}건
반려: {rejected}건
승인율: {approval_rate:.1f}%
반려율: {rejection_rate:.1f}%

수치를 변경하지 말고 한 문장으로 작성해줘.
"""
# f"""...""" : f-string를 사용하여 변수 값을 문자열에 포함시킴
# prompt : LLM에 전달할 프롬프트 생성 

print(prompt)