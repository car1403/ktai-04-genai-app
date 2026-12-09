# 자료 한 건으로 CRUD 함수 작성 · 2시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`app.py`의 item 변수와 POST·GET·PUT·DELETE 함수를 실행하고 입력 항목을 바꿉니다.

## 실행 파일

- [app.py](app.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-01\02-basic-crud
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-01/02-basic-crud
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 서버는 실행한 Terminal을 켜 두고 http://127.0.0.1:8000/docs 를 엽니다. 일반 Python 프로그램은 실행 후 종료됩니다.

Swagger에서 POST `/item`에 `{"name":"연습 자료"}` → GET → PUT으로 이름 변경 → DELETE 순서로 실행합니다. 삭제 후 GET은 404입니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `ItemInput` | 요청 본문의 name 필드를 정합니다. |
| `item` | 현재 자료 한 건을 기억합니다. |
| `create_item → read_item → update_item → delete_item` | Swagger의 네 메서드를 해당 함수와 연결해 봅니다. |

item은 자료 한 건입니다. global item은 함수가 바깥 변수를 바꿀 때 사용합니다. POST는 생성, PUT은 교체, DELETE는 None으로 되돌립니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

ItemInput에 price: int를 추가하세요. create_item과 update_item이 name·price를 함께 저장하도록 수정하고, GET에서 두 값이 나오는지 확인하세요. DELETE 함수는 그대로 사용합니다.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../01-create-server/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../03-memory-notes/README.md)
