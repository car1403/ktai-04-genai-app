# 내 앱으로 전체 기능 연결 · 4시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`app.py`의 질문·DB 예제·모델·저장 연결을 실행한 뒤 `integrated_demo.py`의 요청을 수정합니다.

## 실행 파일

- [app.py](app.py)
- [db.py](db.py)
- [llm.py](llm.py)
- [chat_store.py](chat_store.py)
- [few_shot.py](few_shot.py)
- [integrated_demo.py](integrated_demo.py)
- [web/index.html](web/index.html)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

Supabase는 [상세 설정](../../part-02/04-supabase-setup/SUPABASE-SETUP.md)을 완료합니다. learning_notes 테이블은 04단원에서 생성합니다.

실제 모델을 사용하는 파일의 provider는 openai·gemini·qwen·kt 중 자신의 연결로 맞춥니다. 키·모델 ID는 이전 LLM·프롬프트 과정에서 준비한 설정을 사용합니다.

상담 테이블은 [11단원 SQL](../../part-04/11-answer-and-save/sql/02-chat-logs.sql)을 Supabase SQL Editor에서 실행해 준비합니다. 12단원부터는 11단원에서 저장한 기록을 함께 사용합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-05\15-integrated-app
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-05/15-integrated-app
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 서버는 실행한 Terminal을 켜 두고 http://127.0.0.1:8000/docs 를 엽니다. 일반 Python 프로그램은 실행 후 종료됩니다.

새 Terminal에서 integrated_demo.py를 실행하거나 Swagger를 사용합니다. few_shot=true로 선택된 DB 예제를 가져와 모델을 호출합니다. 기존 `/` 단일 화면은 미리보기입니다. 화면 이동·CRUD·질문 화면 작성은 [Part 06](../../part-06/README.md)에서 진행합니다.

```json
{
  "question": "이번 달 요금을 알려 주세요.",
  "category": "요금",
  "provider": "openai",
  "evidence": "이번 달 총액은 35,000원입니다.",
  "save": true,
  "few_shot": true
}
```

provider는 자신의 제공사로 바꿉니다. 질문 요청은 실제 모델을 호출합니다.

서버를 켜 둔 상태에서 **두 번째 Terminal을 같은 챕터 폴더에 열고** `..\..\.venv\Scripts\python.exe integrated_demo.py`를 실행합니다. 파일의 provider도 자신의 제공사로 맞춥니다. macOS는 `../../.venv/bin/python integrated_demo.py`입니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `answer_question` | few_shot=true이면 먼저 DB 예제를 가져옵니다. |
| `build_prompt → ask_llm` | 입력 문자열 구성과 실제 모델 호출을 연결합니다. |
| `save_chat` | 요청에 따라 대화를 저장하고 결과를 돌려줍니다. |

전체 기능은 이 챕터의 함수와 파일로 연결됩니다. 이번 단원은 Python·API 통합까지 익히고, 화면 작성은 Part 06으로 이어갑니다. API 요청 파일은 서버와 별도로 실행합니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

이 챕터의 integrated_demo.py가 question을 input()으로 받도록 바꾸세요. 응답에서는 답변 본문과 few_shot.used_count를 각각 출력하세요. my-app에 합치는 작업은 Part 통합 복습에서 진행합니다.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../14-build-few-shot/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../REVIEW.md)
