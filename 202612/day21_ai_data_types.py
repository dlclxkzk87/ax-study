import json


def to_row(raw: str):
    data = json.loads(raw)

    hours = data.get("hours")

    if type(hours) is not int:
        return "SCHEMA_ERROR"

    if hours <= 0:
        return "DOMAIN_ERROR"

    return (data["seat"], hours)


# print("A", to_row('{"seat": 7, "hours": 2}'))
# print("B", to_row('{"seat": 8, "hours": true}'))
# print("C", to_row('{"seat": 9, "hours": 0}'))
# print("D", to_row('{"seat": 10, "hours": "3"}'))
# print("E", to_row('{"seat": 11}'))

def request_to_row(raw: str):
    # 1	JSON 파싱 성공	PARSE_ERROR
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return "PARSE_ERROR"
    # 2	역직렬화 결과가 딕셔너리	SCHEMA_ERROR
    if not isinstance(data, dict):
        return "SCHEMA_ERROR"

    request_id = data.get("id")
    status = data.get("status")
    # 3	id의 자료형이 정확히 int	SCHEMA_ERROR
    # 4	status의 자료형이 str	SCHEMA_ERROR
    if type(request_id) is not int or not isinstance(status, str):  
        return "SCHEMA_ERROR"
    # 5	id가 1 이상	DOMAIN_ERROR
    # 6	status가 허용된 상태	DOMAIN_ERROR
    if request_id < 1 or status not in {"pending", "approved", "rejected"}:
        return "DOMAIN_ERROR"
    # 7	모든 검증 통과	(id, status)
    return (request_id, status)


print("A", request_to_row('{"id": 1, "status": "approved"}'))
print("B", request_to_row('{"id": 0, "status": "pending"}'))
print("C", request_to_row('{"id": true, "status": "approved"}'))
print("D", request_to_row('{"id": 3, "status": "unknown"}'))
print("E", request_to_row('{"id": 4}'))
print("F", request_to_row('{"status": "pending"}'))
print("G", request_to_row('{"id": 5, "status": "rejected",}'))
print("H", request_to_row('[1, 2, 3]'))
