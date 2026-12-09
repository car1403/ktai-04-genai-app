# 질문 API와 상담 저장 연결 · 4시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`app.py` → `llm.py` → `chat_store.py` 순서로 실제 질문·답변·저장을 실행합니다.

## 실행 파일

- [app.py](app.py)
- [db.py](db.py)
- [llm.py](llm.py)
- [chat_store.py](chat_store.py)
- [sql/02-chat-logs.sql](sql/02-chat-logs.sql)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

Supabase는 [상세 설정](../../part-02/04-supabase-setup/SUPABASE-SETUP.md)을 완료합니다. learning_notes 테이블은 04단원에서 생성합니다.

실제 모델을 사용하는 파일의 provider는 openai·gemini·qwen·kt 중 자신의 연결로 맞춥니다. 키·모델 ID는 이전 LLM·프롬프트 과정에서 준비한 설정을 사용합니다.

상담 테이블은 [11단원 SQL](../../part-04/11-answer-and-save/sql/02-chat-logs.sql)을 Supabase SQL Editor에서 실행해 준비합니다. 12단원부터는 11단원에서 저장한 기록을 함께 사용합니다.

## 상담 테이블 만들기

SQL Editor 사용이 익숙하지 않으면 [상담 테이블 단계별 안내](../../DATABASE-SETUP.md#6-part-04-상담-테이블-추가하기)를 따라갑니다.

1. 위의 sql/02-chat-logs.sql 파일을 엽니다.
2. Supabase의 같은 프로젝트에서 SQL Editor → 새 쿼리에 파일 전체를 붙여 넣고 Run을 누릅니다.
3. Table Editor → public → ktai_chat_logs에서 열을 확인합니다. 아직 행이 없는 것은 정상입니다.
4. 아래 질문 API를 실행한 뒤 새로고침하고, 응답 record.id와 같은 행을 찾습니다.

| 열 | 이번 실습의 값 |
|---|---|
| id | Python의 uuid4()로 생성. learning_notes의 DB 기본값 방식과 다름 |
| question·answer·evidence | 질문·실제 답변·현재 제공 자료 |
| category·provider·model | 문의 유형·제공사·사용 모델 |
| status | 모델 응답이 있으면 answered |
| helpful | 처음에는 null, 12단원에서 예제 선택 true·해제 false |
| created_at | Python이 만든 UTC 저장 시각 |

SQL의 error_message·elapsed_seconds와 error·sample 상태는 기존 테이블과의 호환용입니다. 이번 예제는 answered 대화만 저장합니다. helpful은 예제로 사용할지 선택하는 값입니다.

이미 테이블이 있으면 삭제하지 말고 열을 비교합니다. SQL을 다시 실행해도 기존 열을 자동 변경하지 않습니다. URL·키·SQL Editor는 모두 같은 프로젝트를 사용합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-04\11-answer-and-save
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-04/11-answer-and-save
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 서버는 실행한 Terminal을 켜 두고 http://127.0.0.1:8000/docs 를 엽니다. 일반 Python 프로그램은 실행 후 종료됩니다.

아래 요청을 Swagger의 POST `/api/answer`에 넣습니다. 응답의 record와 saved를 보고 Supabase의 ktai_chat_logs에서 같은 ID를 찾습니다. save=false는 저장하지 않습니다.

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
| `QuestionInput` | question·category·provider·evidence·save를 받습니다. |
| `answer_question` | 프롬프트를 만들어 실제 모델을 호출합니다. |
| `make_record·save_chat` | 대화에 ID를 붙이고 save=true일 때 DB에 저장합니다. |

make_record는 질문·답변·모델·UUID를 묶습니다. save_chat은 그 딕셔너리를 DB에 보냅니다. 저장만 실패해도 이미 받은 answer를 유지하고 storage_error를 반환합니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

answer_question의 응답에 answer_length 필드를 추가하세요. 값은 실제 모델 답변 문자열의 len()으로 계산합니다. Swagger에서 record.answer의 글자 수와 같은지 확인하세요. save=false일 때도 이 필드는 반환합니다.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../10-call-llm/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../12-history-and-selection/README.md)
