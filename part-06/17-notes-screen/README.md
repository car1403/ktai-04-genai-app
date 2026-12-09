# 17 · 메모 CRUD 화면 만들기 · 2시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [my-app 복습](../REVIEW.md)

## 이번에 만들 화면

메모 화면 → 폼 입력 → POST /notes → 목록 표시 → 수정 버튼 → PUT /notes/{id} → 삭제 버튼 → DELETE /notes/{id}

각 챕터는 독립 실행합니다. app.py와 web 파일이 모두 들어 있어 앞 폴더의 Python 파일을 복사할 필요가 없습니다. 기존 서버는 Ctrl+C로 종료합니다.

## 준비

[Python 환경 설정](../../SETUP.md)을 완료합니다. 추가 패키지는 없으며 과정 최상위의 .venv·.env를 사용합니다.

[Supabase·SQL 준비](../../DATABASE-SETUP.md)를 완료합니다. 17단원은 learning_notes, 18단원은 ktai_chat_logs, 19단원은 두 테이블을 사용합니다. 같은 프로젝트의 기존 데이터를 이어 사용하며 새 DB를 만들지 않습니다.

## 실행하기

과정 최상위에서 새 Terminal을 엽니다.

Windows PowerShell:

```powershell
cd part-06\17-notes-screen
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-06/17-notes-screen
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

브라우저에서 http://127.0.0.1:8000 을 엽니다. HTML 파일을 직접 열거나 Live Server로 실행하지 않습니다. FastAPI가 HTML과 API를 같은 주소에서 제공합니다.

## 화면에서 실습하기

1. 처음 화면 → ‘메모 CRUD’로 이동합니다.
2. 제목과 내용을 입력하고 저장합니다. DB가 만든 ID와 목록이 표시됩니다.
3. ‘수정하기’를 누르면 기존 값이 입력창에 들어갑니다. 내용을 바꾸고 수정 저장합니다.
4. ‘수정 취소·새 메모’로 입력 모드를 전환해 봅니다.
5. 삭제는 본인이 만든 메모로 실행합니다. 확인 창에서 취소하면 요청하지 않습니다.
6. 서버를 재시작하고 새로고침해 DB 데이터가 남아 있는지 확인합니다.

## 코드 읽는 순서

| 위치 | 역할 |
|---|---|
| `memo.html` | 제목·내용 입력창, 저장 버튼, 목록 영역 |
| `notes.js의 editingId` | 새 메모와 수정할 메모를 구분 |
| `notes.js의 loadNotes` | DB 목록을 받아 화면 요소 생성 |
| `app.py의 /notes` | 입력 검증 후 db.py에 CRUD 요청 |

web/common.js의 apiRequest는 fetch 요청과 JSON 응답 처리를 모아 둔 함수입니다. 각 화면의 JS에서 메서드·주소·입력값을 넘깁니다. async·await는 서버 응답을 기다린 뒤 다음 줄을 실행하는 데 사용합니다.

HTML의 id → JavaScript의 getElementById → API 요청 → 응답의 textContent 순서로 한 기능을 따라 읽습니다. 텍스트는 HTML 코드로 삽입하지 않고 글자로 표시합니다.

## 직접 수정하기

화면에 제목 글자 수를 표시하고, 수정 모드에서는 수정 중인 메모 ID도 보이게 하세요. DB 열은 추가하지 않습니다.

먼저 원본 실행을 확인하고, 해당 함수나 HTML 한 부분을 수정한 뒤 다시 실행합니다. 수정한 화면은 브라우저에서 새로고침합니다. 이전 JS가 보이면 강력 새로고침을 사용합니다.

## 실행 코드

- [app.py](app.py)
- [db.py](db.py)
- [web/common.js](web/common.js)
- [web/index.html](web/index.html)
- [web/memo.html](web/memo.html)
- [web/notes.js](web/notes.js)
- [web/style.css](web/style.css)

## 프로젝트로 이어가기

응용 과제의 완료 조건을 실행하고, [my-app 통합 응용](../../my-app/PROJECT-PRACTICE.md)에서 자신의 앱에 반영합니다. 화면 문구뿐 아니라 요청·응답이 바뀌는 기능도 직접 작성합니다.

## 학습 이동

[이전 단계](../16-page-navigation/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../18-llm-screen/README.md)
