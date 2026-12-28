"""
모듈이란?
변수, 함수, 클래스 등의 정의와 실행 코드를 담고 있으며, 다른 코드에서 불러와 사용할 수 있는 단위

응집도
하나의 모듈 내부에 존재하는 기능들이 서로 얼마나 밀접하게 관련되어 있는지를 의미 -> 높을수록 좋음
결합도
서로 다른 모듈이 얼마나 강하게 의존하고 있는지를 의미 -> 낮을수록 좋음

로깅(Logging)
    로그(Log)란?
    프로그램이 실행되는 과정에서 발생하는 사건이나 상태를 기록한 정보
이러한 정보를 기록하는 행위 

로그 레벨
레벨            숫자            의미            대표 사례
DEBUG           10          상세 디버깅 정보    변수값, 처리 단계 확인
INFO            20          일반적인 실행 정보  신청 처리 완료
WARNING         30          주의가 필요한 상황  잘못된 입력값 발견
ERROR           40          기능 수행 실패      DB 저장 실패
CRITICAL        50          매우 심각한 장애    필수 시스템 시작 불가

format 방식
기존 방식
(f"status={status}")
지연 방식 - 로그 메시지의 문자열 조합을 실제 메시지 형식화가 필요한 시점가지 지연할 수 있다.
("status=%s", status)
"""

# 2026.12.17
# 모듈 분리 및 로깅

import logging
import day

if __name__ == "__main__":

    # 로깅 기본 설정
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )
    # 로깅 환경 설정 매개변수
        # level : 최소 로그 수준 설정
        # format : 로그 출력 형식 설정 
        # filename : 로그를 저장할 파일 지정
        # filemode : 파일 기록 방식 지정
        # datefmt : 날짜 및 시간 표현 방식 설정 

    # format 문자열
        # %(asctime)s : 로그 발생 시각
        # %(levelname)s : 로그 수준
        # %(message)s : 실제 메시지
        # %(name)s : 로거 이름
        # %(lineno)d : 코드 줄 번호 

    # 합성 신청 데이터
    request_id = 1
    status = "approved"

    # 로그 레벨별 메시지 기록
    logging.debug("상태 검증을 시작합니다.")

    logging.info("프로그램 실행")

    logging.info(
        "request_id=%s status=%s",          # %s : 전달받은 값을 문자열로 표현할 위치를 지정한다.
        request_id,
        status
    )

    logging.warning("잘못된 신청 상태 발견")

    logging.error("데이터 저장 실패")

    logging.critical("시스템 심각한 장애 발생")

    print("프로그램 종료")








