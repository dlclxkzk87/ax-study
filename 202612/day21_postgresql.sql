-- 2026.12.21
-- PostgreSQL 설치 및 접속

/*
1. PostgreSQL이란?
    오픈소스 객체 관계형 데이터베이스 관리 시스템(ORDBMS)

2. PostgreSQL 서버와 psql의 차이
    PostgreSQL 서버 : 데이터 관리 및 SQL 실행
    psql : SQL 전달 및 결과 출력

3. psql --version과 SELECT version()의 차이
    psql --version : 클라이언트 버전 확인, 서버 접속 불필요
    SELECT version(); : 서버 버전 확인, 서버 접속 필요

4. 클러스터(Cluster)란?
    하나의 서버 인스턴스가 관리하는 데이터베이스들의 집합

5. OS 사용자, DB 사용자, Database의 차이
    OS 사용자 : 운영체제의 사용자 계정
    DB 사용자 : 데이터베이스 접근 및 작업 권한을 가진 역할
    Database : 데이터를 저장하고 관리하는 논리적 공간

6. SQL과 메타 명령어의 차이
    SQL
        예시 : SELECT version();
        실행 주체 : PostgreSQL 서버

    메타 명령어
        예시 : \conninfo
        해석 주체 : psql 클라이언트
*/

-- 실습 1. PostgreSQL 서버 버전 조회
SELECT version();

-- 실습 2. 현재 데이터베이스 및 사용자 조회
SELECT
    current_database(),
    current_user;

-- 실습 3. 별칭을 활용한 접속 정보 통합 조회
SELECT
    version() AS server_version,
    current_database() AS database_name,
    current_user AS user_name;

-- 실행 방법
-- sudo -u postgres psql -d postgres < day21_postgresql.sql