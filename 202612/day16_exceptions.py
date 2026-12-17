# 2026.12.16
# 예외 클래스와 입력값 검증
from day15_dataclass import Request


# ValueError를 상속받는 사용자 정의 예외 클래스
class InvalidStatus(ValueError):
    pass

# 신청 상태가 허용된 값인지 검증하는 함수
def change(status: str) -> str:
    # str : 매개변수 타입 힌트, -> str : 정상 반환값 타입 힌트
    # 허용된 상태값에 포함되지 않으면 예외 발생
    if status not in {"approved", "pending", "rejected"}:
        raise InvalidStatus(status)     # raise : 예외 발생 

    # 검증을 통과한 상태값 반환
    return status

def update_status(request:Request, status: str) -> None:
    
    # 1. change() 함수를 사용하여 상태값 검증
    validated_status = change(status)
    # 2. 검증된 상태값을 기존 객체의 status에 저장
    request.status = validated_status

if __name__ == "__main__":

    # 사용자 정의 예외 객체 생성
    error = InvalidStatus("unknown")

    # 예외 객체의 자료형 확인
    print(type(error))

    # 예외 객체의 문자열 표현 출력
    print(error)

    # 예외 객체에 전달된 인수를 튜플로 확인
    print(error.args)
    # args는 예외 클래스인 BaseException에서 제공하는 속성
    # 예외 객체에 전달된 인수를 튜플 형태로 보관한다.

    # 예외 객체의 상속 관계 확인
    # print(isinstance(error, InvalidStatus))
    # print(isinstance(error, ValueError))
    # print(isinstance(error, Exception))

    # print("예외 객체 생성 완료")

    # 생성한 예외 객체를 이용하여 예외 발생
#    raise error
    
    # print(type(error))
    # print(error)
    # print(error.args)

# print("프로그램 종료")

    r = Request(1)

    print(f"초기 상태: {r.status}")

    statuses = ["approved", "unknown", "rejected"]

    # TODO 3. 반복문 작성
    for status in statuses :
        # TODO 4. try문 작성
        try : 
            # TODO 5. update_status() 함수 호출
            update_status(r,status)
            # TODO 6. 변경된 객체의 상태 출력
            print(f"변경된 상태: {r.status}")
        # TODO 7. InvalidStatus 예외 처리
        except InvalidStatus as error:
            # TODO 8. 잘못된 입력값 출력
            print(f"잘못된 입력값: {error}")
            # TODO 9. 기존 객체의 상태 출력
            print(f"기존 상태: {r.status}")
    print(f"최종 상태: {r.status}")



    
"""
type() 과 isinstance() 의 차이

구분                type()                  isinstance()
목적            객체의 실제타입 확인        특정 클래스의 인스턴스인지 검사
상속관계        정확한 타입 비교시 고려 X       고려함
반환값          클래스 객체                 Boolean

"""
