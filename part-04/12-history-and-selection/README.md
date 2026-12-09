# 상담 조회·선택 API 직접 작성 · 3시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`app.py`의 기록 조회·선택 주소와 `chat_store.py`의 SELECT·UPDATE를 읽고 수정합니다.

## 실행 파일

- [app.py](app.py)
- [db.py](db.py)
- [llm.py](llm.py)
- [chat_store.py](chat_store.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

Supabase는 [상세 설정](../../part-02/04-supabase-setup/SUPABASE-SETUP.md)을 완료합니다. learning_notes 테이블은 04단원에서 생성합니다.

실제 모델을 사용하는 파일의 provider는 openai·gemini·qwen·kt 중 자신의 연결로 맞춥니다. 키·모델 ID는 이전 LLM·프롬프트 과정에서 준비한 설정을 사용합니다.

상담 테이블은 [11단원 SQL](../../part-04/11-answer-and-save/sql/02-chat-logs.sql)을 Supabase SQL Editor에서 실행해 준비합니다. 12단원부터는 11단원에서 저장한 기록을 함께 사용합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-04\12-history-and-selection
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-04/12-history-and-selection
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 서버는 실행한 Terminal을 켜 두고 http://127.0.0.1:8000/docs 를 엽니다. 일반 Python 프로그램은 실행 후 종료됩니다.

POST `/api/answer`로 저장한 뒤 GET `/api/logs`에서 ID를 복사합니다. POST `/api/feedback`에 `{"record_id":"복사한 UUID","helpful":true}`를 보내 예제로 선택합니다. false로 선택을 해제할 수 있습니다.

```json
{
  "question": "이번 달 요금을 알려 주세요.",
  "category": "요금",
  "provider": "openai",
  "evidence": "이번 달 총액은 35,000원입니다.",
  "save": true
}
```

provider는 자신의 제공사로 바꿉니다. 질문 요청은 실제 모델을 호출합니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `GET /api/logs` | 기록 목록에서 사용할 ID를 찾습니다. |
| `POST /api/feedback` | record_id와 helpful로 예제 사용 여부를 저장합니다. |
| `POST /api/logs` | 이미 받은 record를 같은 ID로 저장 재시도합니다. 모델을 다시 호출하지 않습니다. |

helpful은 이번 수업에서 예시 선택 여부로 씁니다. 같은 ID의 값만 update합니다. 저장 재시도는 받은 record를 그대로 보내며 같은 ID를 중복 생성하거나 피드백을 덮어쓰지 않습니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

상담 목록에 category 필터를 추가하세요. 인자가 없으면 전체, 있으면 같은 유형만 DB에서 조회하게 구현하세요.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../11-answer-and-save/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../REVIEW.md)
