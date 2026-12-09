# 내 FastAPI에 DB CRUD 연결 · 3시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`app.py`의 각 `/notes` 함수가 `db.py`의 함수를 호출하는 위치를 읽고 입력·반환값을 수정합니다.

## 실행 파일

- [app.py](app.py)
- [db.py](db.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

Supabase는 [상세 설정](../../part-02/04-supabase-setup/SUPABASE-SETUP.md)을 완료합니다. learning_notes 테이블은 04단원에서 생성합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-03\08-db-api
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-03/08-db-api
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 서버는 실행한 Terminal을 켜 두고 http://127.0.0.1:8000/docs 를 엽니다. 일반 Python 프로그램은 실행 후 종료됩니다.

Swagger의 `/notes`에서 생성·조회·수정·삭제합니다. 생성한 메모는 서버를 껐다 켜도 남습니다. 정상 입력으로 연결부터 익히고 예외 응답은 다음 단원에서 다룹니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `NoteInput과 주소의 note_id` | HTTP 요청에서 값을 받습니다. |
| `db.create_note 등` | HTTP 함수가 DB 함수에 값을 전달합니다. |
| `return` | DB 결과를 JSON 응답으로 보냅니다. |

API 함수는 HTTP 입력을 받고 이 챕터의 db 함수를 호출해 그 반환값을 돌려줍니다. 주소는 /notes로 유지하지만 notes 딕셔너리 대신 Supabase가 저장소가 됩니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

이 폴더의 db.py에 제목 목록을 반환하는 list_titles()를 직접 작성하세요. app.py에는 이 함수를 호출하는 GET /note-titles API를 추가하세요. 07단원의 함수 구조를 참고하되 현재 폴더의 두 파일 안에서 완성합니다.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../../part-02/REVIEW.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../09-input-and-errors/README.md)
