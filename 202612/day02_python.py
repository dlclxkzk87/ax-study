rows = [
    {"status": "approved"},
    {"status": "pending"},
    {"status": "approved"}
]

# 방법 1. 일반적인 반복문
count = 0

for r in rows:
    if r["status"] == "approved":
        count += 1

print("반복문 결과:", count)


# 방법 2. 리스트 컴프리헨션
count_list = sum([
    r["status"] == "approved"
    for r in rows
])

print("리스트 컴프리헨션 결과:", count_list)


# 방법 3. 제너레이터 표현식
count_generator = sum(
    r["status"] == "approved"
    for r in rows
)

print("제너레이터 결과:", count_generator)