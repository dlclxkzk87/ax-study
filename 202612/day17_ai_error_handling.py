# 파싱(Parsing) : 일정한 문법으로 작성된 데이터를 분석하여 프로그램이 처리할 수 있는 구조로 변환하는 과정
import json

text = '{"approved_count": 5}'
data = json.loads(text)
print(data) # {'approved_count': 5}
print(data["approved_count"])       # 5

# text = '{"approved_count": 5,}'
# data = json.loads(text)
# print(data)                 # json.decoder.JSONDecodeError
"""
    입력 데이터                       오류 원인
`{approved_count: 5}`            키의 큰따옴표 누락
`{"approved_count": 5,}`            마지막 쉼표
`{"approved_count": 5`           닫는 중괄호 누락
`{'approved_count': 5}`             작은따옴표 사용
`{"approved_count": True}`      JSON에서 허용되지 않는 대문자 Boolean
JSON에서는 True, False, None 대신에 true, false, null 을 사용한다.
"""
