# 학습 순서와 실행 파일

[전체 목차](README.md)

각 폴더에서 작은 프로그램을 실행·수정한 뒤 Part 마지막에 my-app을 직접 확장합니다. API는 챕터의 app.py, DB·모델 단독 실습은 해당 Python 파일로 시작합니다.

| 챕터 | 이 폴더에서 실행하고 읽을 파일 |
|---|---|
| [01 · app.py부터 첫 서버 만들기](part-01/01-create-server/README.md) | `app.py` |
| [02 · 자료 한 건으로 CRUD 함수 작성](part-01/02-basic-crud/README.md) | `app.py` |
| [03 · 여러 메모를 ID로 다루는 CRUD](part-01/03-memory-notes/README.md) | `app.py` |
| [Part 01 마무리 · 첫 Render 배포](part-01/03a-render-deploy/README.md) | `app.py` · `requirements.txt` · `.python-version` |
| [04 · Supabase 설정과 연결 코드 작성](part-02/04-supabase-setup/README.md) | `db.py` · `connect_demo.py` · `sql/01-learning-notes.sql` |
| [05 · Python으로 생성·조회 프로그램 작성](part-02/05-create-read/README.md) | `db.py` · `crud_create.py` · `crud_read.py` |
| [06 · Python으로 수정·삭제 프로그램 작성](part-02/06-update-delete/README.md) | `db.py` · `crud_update.py` · `crud_delete.py` |
| [07 · 작성한 CRUD를 함수로 정리](part-02/07-crud-functions/README.md) | `db.py` · `crud_demo.py` |
| [08 · 내 FastAPI에 DB CRUD 연결](part-03/08-db-api/README.md) | `app.py` · `db.py` |
| [09 · 입력 검사와 없는 데이터 처리 작성](part-03/09-input-and-errors/README.md) | `app.py` · `db.py` |
| [10 · 실제 모델 호출 함수 직접 작성](part-04/10-call-llm/README.md) | `llm.py` · `llm_demo.py` |
| [11 · 질문 API와 상담 저장 연결](part-04/11-answer-and-save/README.md) | `app.py` · `db.py` · `llm.py` · `chat_store.py` · `sql/02-chat-logs.sql` |
| [12 · 상담 조회·선택 API 직접 작성](part-04/12-history-and-selection/README.md) | `app.py` · `db.py` · `llm.py` · `chat_store.py` |
| [13 · 선택한 DB 기록 조회 코드 작성](part-05/13-load-examples/README.md) | `db.py` · `few_shot.py` · `example_demo.py` |
| [14 · 반복문으로 예시·질문 구성](part-05/14-build-few-shot/README.md) | `db.py` · `llm.py` · `few_shot.py` · `prompt_demo.py` |
| [15 · 내 앱으로 전체 기능 연결](part-05/15-integrated-app/README.md) | `app.py` · `db.py` · `llm.py` · `chat_store.py` · `few_shot.py` · `integrated_demo.py` · `web/index.html` |
| [16 · 화면 이동과 서버 상태 확인](part-06/16-page-navigation/README.md) | `app.py` · `web/*.html` · `web/*.js` · `web/style.css` |
| [17 · 메모 CRUD 화면 만들기](part-06/17-notes-screen/README.md) | `app.py` · `web/*.html` · `web/*.js` · `web/style.css` |
| [18 · 실제 LLM 질문과 대화 기록 화면](part-06/18-llm-screen/README.md) | `app.py` · `web/*.html` · `web/*.js` · `web/style.css` |
| [19 · 화면 통합과 DB Few-shot 연결](part-06/19-history-and-few-shot/README.md) | `app.py` · `web/*.html` · `web/*.js` · `web/style.css` |

설정은 과정 최상위의 .venv·.env를 함께 사용합니다. 챕터의 Python 파일은 자체적으로 준비되어 있지만 DB 테이블과 기록은 앞 실습에서 만든 것을 이어 씁니다.
