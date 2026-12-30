-- 2026.12.22 (화) | 코딩·프로젝트 개발
-- AI 기반 데이터안심구역 운영지원 플랫폼
-- PostgreSQL 16 | ax_study 데이터베이스 | public.requests
--
-- 실행 전 \conninfo로 ax_study 접속 여부 확인
-- public.requests 테이블이 없는 경우에만 생성문 1회 실행
-- 기존 테이블이 있는 경우 생성문 재실행 생략
-- \d public.requests 명령으로 테이블 구조 확인

/*
[학습 필기]

1. 데이터 정의어(DDL, Data Definition Language)
   - 테이블 등 데이터베이스 객체의 구조를 정의하는 SQL 명령어
   - CREATE로 객체 생성, ALTER로 구조 변경, DROP으로 객체 삭제
   - 이번 실습에서 CREATE TABLE로 신청번호와 신청 상태의 저장 규칙 설정

2. PRIMARY KEY의 특징
   - 기본키(Primary Key)를 통한 각 행의 고유 식별
   - id를 기본키로 지정하여 중복값과 NULL 입력 차단
   - 정수형 기본키에 음수와 0도 허용
   - 신청번호를 1 이상으로 제한하려면 CHECK (id >= 1) 추가 필요

3. NOT NULL의 역할
   - 필수 항목의 NULL 입력 차단
   - 신청 상태 누락 방지를 위해 status에 NOT NULL 지정

4. CHECK의 역할
   - 조건식의 결과가 FALSE인 경우에만 입력 거부
   - 신청 상태의 허용값을 pending, approved, rejected로 제한
   - 문자열 'unknown'은 허용 목록에 없어 FALSE로 판정
   - NULL과 허용 목록을 비교한 결과는 UNKNOWN이므로 CHECK 통과
   - 허용 목록에 없는 값과 NULL을 모두 차단하기 위해 CHECK와 NOT NULL 병행 적용

5. NULL과 빈 문자열의 차이
   - NULL은 값이 없거나 알려지지 않은 상태
   - 빈 문자열('')은 길이가 0인 문자열
   - PostgreSQL에서 빈 문자열 입력 시 NOT NULL 통과, 신청 상태의 CHECK 위반
   - psql에서 \pset null '[NULL]' 설정으로 NULL과 빈 문자열 구분 가능

6. Python과 데이터베이스 양쪽에서 검증하는 이유
   - Python에서 잘못된 입력을 조기에 발견하고 사용자에게 오류 원인 안내
   - SQL 직접 실행이나 별도 프로그램을 통한 데이터 적재 시 Python 검증 누락 가능
   - DB 제약조건으로 모든 입력 경로에 동일한 규칙을 적용하여 데이터 무결성 유지

7. BEGIN, COMMIT, ROLLBACK의 차이
   - BEGIN으로 트랜잭션 시작
   - COMMIT으로 변경 사항 확정
   - ROLLBACK으로 현재 트랜잭션의 미확정 변경 사항 취소
   - 이번 실습에서 ROLLBACK 후 BEGIN 전에 생성한 테이블은 유지, 실습 중 입력한 5건은 취소

8. 접속 위치 문제와 해결 과정
   - 최초 테이블 생성 시 프롬프트는 postgres=#
   - ax_study로 전환 후 \dt 조회 결과에 requests 테이블 미표시
   - \c ax_study로 실습 DB에 접속한 상태에서 테이블 생성문 재실행
   - \dt와 \d public.requests로 테이블 목록 및 구조 확인
   - \conninfo로 현재 접속 위치 확인
   - 재발 방지를 위해 DDL 실행 전 접속 DB와 대상 스키마 확인
*/

-- 신청번호를 기본키로 지정하고 신청 상태는 세 가지 값만 허용
CREATE TABLE public.requests (
    id INTEGER PRIMARY KEY,
    status TEXT NOT NULL
        CHECK (status IN ('pending', 'approved', 'rejected'))
);

/*
[제약조건 테스트 기록 | 자동 실행되지 않음]

실습 조건
- 비어 있는 실습용 테이블 사용
- psql 대화형 화면에서 아래 명령을 순서대로 한 문장씩 실행
- 오류 발생 후에도 다음 사례를 확인할 수 있도록 각 INSERT 문을 개별 실행

-- 1. 대화형 입력에서 오류가 발생한 문장만 취소하도록 설정
\set ON_ERROR_ROLLBACK interactive
BEGIN;

-- 2. 정상 입력 예시 | 실습에서 확인한 초기 3행을 하나의 INSERT 문으로 재구성
INSERT INTO public.requests (id, status)
VALUES
    (1, 'pending'),
    (2, 'approved'),
    (3, 'rejected');

SELECT id, status FROM public.requests ORDER BY id;

-- 3. 제약조건 및 경계값 검사

-- A. 거부 | 기존 신청번호 1과 중복되어 기본키 제약조건 위반
INSERT INTO public.requests (id, status) VALUES (1, 'approved');

-- B. 거부 | 허용 목록에 없는 문자열 'unknown' 입력으로 CHECK 위반
INSERT INTO public.requests (id, status) VALUES (4, 'unknown');

-- C. 거부 | status에 NULL 입력으로 NOT NULL 위반
INSERT INTO public.requests (id, status) VALUES (5, NULL);

-- D. 거부 | 기본키 id에 NULL 입력으로 NOT NULL 위반
INSERT INTO public.requests (id, status) VALUES (NULL, 'pending');

-- E. 거부 | 허용 목록에 없는 빈 문자열 입력으로 CHECK 위반
INSERT INTO public.requests (id, status) VALUES (6, '');

-- F. 성공 | 음수를 제한하는 조건이 없어 신청번호 -1 허용
INSERT INTO public.requests (id, status) VALUES (-1, 'approved');

-- G. 성공 | 0을 제한하는 조건이 없어 신청번호 0 허용
INSERT INTO public.requests (id, status) VALUES (0, 'pending');

-- 4. 초기 3건과 추가 2건을 합쳐 총 5행 조회
-- 신청번호 오름차순 정렬 결과는 -1, 0, 1, 2, 3
SELECT id, status FROM public.requests ORDER BY id;

-- 5. ROLLBACK으로 입력 취소 후 조회 결과 0행 확인
ROLLBACK;
SELECT id, status FROM public.requests ORDER BY id;
\set ON_ERROR_ROLLBACK off
*/
