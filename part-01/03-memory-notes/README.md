# 여러 메모를 ID로 다루는 CRUD · 3시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`app.py`의 notes 딕셔너리와 ID별 CRUD를 실행하고 새 조회 함수를 만듭니다.

## 실행 파일

- [app.py](app.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-01\03-memory-notes
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-01/03-memory-notes
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 서버는 실행한 Terminal을 켜 두고 http://127.0.0.1:8000/docs 를 엽니다. 일반 Python 프로그램은 실행 후 종료됩니다.

POST `/notes`에 `{"title":"첫 메모","content":"실습 중입니다."}`를 넣습니다. 반환된 id를 복사해 상세 조회·수정·삭제합니다. 서버가 재시작되면 메모가 사라집니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `NoteInput` | title·content를 받습니다. |
| `uuid4()와 notes` | 새 ID를 만들고 딕셔너리에 보관합니다. |
| `get_note·update_note·delete_note` | 주소의 ID로 같은 메모를 찾습니다. |

notes는 ID별 딕셔너리입니다. uuid4()는 새 ID를 만들고, 주소의 UUID는 문자열로 바꿔 딕셔너리에서 찾습니다. NoteInput은 JSON 본문의 필드를 정합니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

GET /note-count를 새로 작성해 저장된 메모 개수를 {"count": 숫자}로 반환하세요.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../02-basic-crud/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../REVIEW.md)
