# 선택한 DB 기록 조회 코드 작성 · 3시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`example_demo.py`에서 시작해 `few_shot.py`의 DB 조회 조건과 제한 개수를 바꿉니다.

## 실행 파일

- [db.py](db.py)
- [few_shot.py](few_shot.py)
- [example_demo.py](example_demo.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

Supabase는 [상세 설정](../../part-02/04-supabase-setup/SUPABASE-SETUP.md)을 완료합니다. learning_notes 테이블은 04단원에서 생성합니다.

이번 example_demo.py는 모델을 호출하지 않습니다. 아래에서 새 대화를 준비할 때만 자신의 모델 연결이 필요합니다.

상담 테이블은 [11단원 SQL](../../part-04/11-answer-and-save/sql/02-chat-logs.sql)을 Supabase SQL Editor에서 실행해 준비합니다. 12단원부터는 11단원에서 저장한 기록을 함께 사용합니다.

## 예제 데이터 준비

처음에는 선택된 대화가 없어 []가 나올 수 있습니다. 다음 순서로 한 건 준비합니다.

Part 04에서 이미 같은 category의 대화를 저장하고 helpful=true로 선택했다면 이 준비는 생략합니다. 서버를 다시 켜거나 모델을 다시 호출하지 않고 example_demo.py부터 실행할 수 있습니다.

1. [12단원](../../part-04/12-history-and-selection/README.md)의 서버를 실행합니다.
2. Swagger에서 POST /api/answer를 category=요금, save=true로 실행합니다. 자신의 provider를 사용합니다.
3. 응답 record.id를 복사해 POST /api/feedback에 `{"record_id":"복사한 UUID","helpful":true}`를 보냅니다.
4. 서버를 Ctrl+C로 종료하고 이번 챕터의 example_demo.py를 실행합니다. DB 기록은 서버를 꺼도 남습니다.

예제가 없어도 프로그램은 []를 반환합니다. 연결 오류는 빈 결과와 달리 DBError가 발생합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-05\13-load-examples
..\..\.venv\Scripts\python.exe example_demo.py
```

macOS:

```bash
cd part-05/13-load-examples
../../.venv/bin/python example_demo.py
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 이 챕터는 FastAPI 서버를 켜지 않습니다. Python 프로그램은 실행 후 종료됩니다.

같은 유형·예제 선택 상태인 대화만 최대 두 건 출력됩니다. 결과가 `[]`이면 Part 04에서 대화를 저장하고 helpful=true로 선택한 뒤 다시 실행합니다. 이 프로그램은 모델을 호출하지 않습니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `category` | 가져올 대화 유형을 정합니다. |
| `load_examples` | 같은 유형·answered·helpful=true 조건으로 조회합니다. |
| `order·limit` | 최근 기록부터 최대 두 건을 가져옵니다. |

category·status·helpful을 DB 조건으로 지정합니다. 최근순 정렬 뒤 두 건으로 제한합니다. []는 빈 결과이고 DBError는 연결 실패입니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

load_examples에 limit 인자를 추가하고 최대 세 건까지 선택해서 조회하도록 함수와 example_demo.py의 호출 인자를 함께 수정하세요.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../../part-04/REVIEW.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../14-build-few-shot/README.md)
