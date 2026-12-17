# ax-study

데이터 이용 신청을 검증하고 승인 현황을 집계하는 Python 실습 저장소입니다. 합성 신청 데이터를 사용해 **AI가 생성한 요약을 원본 집계와 대조하는 방법**을 학습합니다.

## Vision

AI 기술의 발전을 현실의 문제 해결로 연결하고,
인간의 삶을 개선하며 활동 가능성을 확장하는
지능형 시스템을 개발하는 것을 목표로 합니다.

데이터 엔지니어링과 소프트웨어 개발을 기반으로
에너지와 제조 산업에서 전문성을 확보하고,
장기적으로 로봇과 우주항공 분야까지
AI 기술의 적용 범위를 확장하고자 합니다.

## Long-Term Research Interests

- Data Engineering
- Applied Artificial Intelligence
- Energy Intelligence
- Industrial AI
- Optimization and Simulation
- Robotics and Physical AI
- Intelligent Autonomous Systems
- Space AI

## Current Focus

Industrial Energy Intelligence Platform

산업 에너지 데이터를 활용한 수요 예측,
이상탐지 및 운영 의사결정 지원 시스템 개발

## Main Project

### Industrial Energy Intelligence Platform

AI 기반 산업 에너지 예측·이상탐지 및 운영 의사결정 지원 시스템

- 산업 에너지 데이터 수집 및 품질 관리
- 시계열 기반 전력 수요 예측
- 비정상적인 에너지 소비 패턴 탐지
- 에너지 비용 분석 및 최적화 시뮬레이션
- LLM과 RAG를 활용한 분석 및 의사결정 지원
- 데이터 파이프라인 구축 및 서비스 운영 자동화

## 월별 실습

실습 코드와 테스트, 예제 데이터는 연월(`YYYYMM`)별로 관리합니다. 각 폴더의 README에서 해당 월의 실습 방법을 확인할 수 있습니다.

| 학습 기록 | 코딩·프로젝트 | 데이터·AI |
| --- | --- | --- |
| [2026년 12월](./202612/README.md) | CSV 처리, 입력 검증, 클래스와 `dataclass`, 단위 테스트 | 데이터 품질, JSON 직렬화·역직렬화, 구조화 출력 검증 |

## 실행 방법

개발 환경은 Windows의 WSL, VS Code, Python 3.12.3입니다. 아래 명령은 저장소 최상위 폴더인 `ax-study`에서 시작합니다.

### 1. 가상환경 준비

기존 `.venv`가 있으면 활성화만 합니다.

```bash
source .venv/bin/activate
python --version
```

처음 내려받은 저장소에 `.venv`가 없으면 Python 3.12로 가상환경을 만들고 테스트 도구를 설치합니다.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
```

### 2. 12월 실습 실행

일부 예제는 현재 작업 폴더에서 `requests.csv`를 찾습니다. 먼저 월별 폴더로 이동한 뒤 실습 파일을 실행합니다.

```bash
cd 202612
python day15_ai_structured_output.py
```

### 3. 테스트 실행

`202612` 폴더에서 다음 명령을 실행하면 해당 폴더의 테스트를 함께 검사합니다.

```bash
python -m pytest -q
```

실패한 테스트가 있으면 출력에 표시된 파일명과 예상값, 실제값을 비교합니다. 테스트를 마친 뒤 `cd ..`로 저장소 최상위 폴더에 돌아갈 수 있습니다.

## 검증 예시

전체 신청이 10건이고 원본에서 집계한 승인 건수가 5건인 경우를 가정합니다. 각 행은 해당 단계에서 걸러야 할 입력입니다.

| 검증 단계 | 입력 예시 | 실패 이유 |
| --- | --- | --- |
| JSON 문법 | `{"approved_count": 5,}` | 마지막 값 뒤에 쉼표가 있습니다. |
| 자료형 | `{"approved_count": true}` | 승인 건수에 논리값이 들어왔습니다. |
| 도메인 제약 | `{"approved_count": 11}` | 전체 신청 건수를 초과합니다. |
| 원본 대조 | `{"approved_count": 4}` | 허용 범위에 있지만 실제 승인 건수와 다릅니다. |

## 데이터 및 보안

- 합성 데이터와 사용이 허용된 공개 데이터만 사용합니다.
- 개인정보, 사내 비공개 자료, API 키와 비밀번호는 저장소에 올리지 않습니다.
- 커밋 전에 `git status --short`와 `git diff --cached`로 변경 내역을 확인하고 `.env`, `.venv/`, 캐시 파일을 제외합니다.
