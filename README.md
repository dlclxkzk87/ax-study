# 합성 신청 데이터 생성 및 검증

## 실습 목적

실습용 합성 신청 데이터 10건을 `requests.csv`에 저장하고, 데이터가 정확히 10행이며 모든 ID가 고유한지 검증한다.

## 실행 환경

WSL에서 Python 3.12.3을 사용했다. 프로젝트 폴더에서 가상환경을 활성화한다.

```bash
source .venv/bin/activate
```

## 실행 방법

첫 번째 명령은 `requests.csv`를 생성하고, 두 번째 명령은 이 파일을 읽어 전체 행 수와 고유 ID 수를 검사한다.

```bash
python day03_requests.py
python day03_verify.py
```

## 예상 결과

```text
전체 행 수: 10
고유 ID 수: 10
검증 통과!
```