# 19 · 화면 통합과 DB Few-shot 연결 · 1.5시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [my-app 복습](../REVIEW.md)

## 이번에 만들 화면

기록 화면에서 예제 선택 → 같은 유형의 예제 조회 → 질문 화면에서 Few-shot 선택 → 실제 답변과 사용 예제 수 확인

각 챕터는 독립 실행합니다. app.py와 web 파일이 모두 들어 있어 앞 폴더의 Python 파일을 복사할 필요가 없습니다. 기존 서버는 Ctrl+C로 종료합니다.

## 준비

[Python 환경 설정](../../SETUP.md)을 완료합니다. 추가 패키지는 없으며 과정 최상위의 .venv·.env를 사용합니다.

[Supabase·SQL 준비](../../DATABASE-SETUP.md)를 완료합니다. 17단원은 learning_notes, 18단원은 ktai_chat_logs, 19단원은 두 테이블을 사용합니다. 같은 프로젝트의 기존 데이터를 이어 사용하며 새 DB를 만들지 않습니다.

LLM 키·모델 ID는 앞 과정과 같습니다. 화면의 제공사를 자신의 설정에 맞춥니다. 실제 모델 요청은 ‘실제 모델에 질문’ 버튼을 누를 때 발생합니다.

## 실행하기

과정 최상위에서 새 Terminal을 엽니다.

Windows PowerShell:

```powershell
cd part-06\19-history-and-few-shot
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-06/19-history-and-few-shot
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

브라우저에서 http://127.0.0.1:8000 을 엽니다. HTML 파일을 직접 열거나 Live Server로 실행하지 않습니다. FastAPI가 HTML과 API를 같은 주소에서 제공합니다.

## 화면에서 실습하기

1. 먼저 질문 화면에서 대화 저장을 선택하고 실제 대화 한 건을 만듭니다. 이미 기록이 있으면 재사용합니다.
2. ‘대화 기록·예제 선택’으로 이동해 원하는 대화를 ‘예제로 선택’합니다.
3. 같은 유형을 골라 ‘이 유형의 예제 조회’를 누릅니다. 최대 두 건의 질문·답변과 ID가 표시됩니다.
4. AI 질문 화면으로 이동해 같은 유형과 ‘선택한 DB 예제 사용’을 고르고 질문합니다.
5. 응답 아래 사용 예제 수가 1 또는 2인지 확인합니다. 선택된 기록이 없는 유형은 0건으로 진행합니다.
6. 메모 화면도 이동해 CRUD가 독립적으로 동작하는지 확인합니다. 예제 선택·기록 조회·메모 CRUD는 모델을 호출하지 않습니다.

## 코드 읽는 순서

| 위치 | 역할 |
|---|---|
| `history.js의 changeSelection` | record_id·helpful을 서버에 보내 예제 선택 |
| `GET /api/examples` | 선택된 같은 유형 예제를 최대 두 건 조회 |
| `chat.js의 fewShot` | 체크 상태를 few_shot 필드로 전달 |
| `app.py → few_shot.py → llm.py` | 예제 조회 → 프롬프트 구성 → 실제 모델 호출 |

web/common.js의 apiRequest는 fetch 요청과 JSON 응답 처리를 모아 둔 함수입니다. 각 화면의 JS에서 메서드·주소·입력값을 넘깁니다. async·await는 서버 응답을 기다린 뒤 다음 줄을 실행하는 데 사용합니다.

HTML의 id → JavaScript의 getElementById → API 요청 → 응답의 textContent 순서로 한 기능을 따라 읽습니다. 텍스트는 HTML 코드로 삽입하지 않고 글자로 표시합니다.

## 직접 수정하기

처음 화면에 최근 메모 수와 최근 대화 수를 조회해 표시하세요. 조회 결과 개수와 DB 전체 건수를 구분합니다.

먼저 원본 실행을 확인하고, 해당 함수나 HTML 한 부분을 수정한 뒤 다시 실행합니다. 수정한 화면은 브라우저에서 새로고침합니다. 이전 JS가 보이면 강력 새로고침을 사용합니다.

## 실행 코드

- [app.py](app.py)
- [chat_store.py](chat_store.py)
- [db.py](db.py)
- [few_shot.py](few_shot.py)
- [llm.py](llm.py)
- [web/chat.html](web/chat.html)
- [web/chat.js](web/chat.js)
- [web/common.js](web/common.js)
- [web/history.html](web/history.html)
- [web/history.js](web/history.js)
- [web/index.html](web/index.html)
- [web/memo.html](web/memo.html)
- [web/notes.js](web/notes.js)
- [web/style.css](web/style.css)

## 프로젝트로 이어가기

응용 과제의 완료 조건을 실행하고, [my-app 통합 응용](../../my-app/PROJECT-PRACTICE.md)에서 자신의 앱에 반영합니다. 화면 문구뿐 아니라 요청·응답이 바뀌는 기능도 직접 작성합니다.

## 학습 이동

[이전 단계](../18-llm-screen/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../REVIEW.md)
