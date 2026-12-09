# app.py부터 첫 서버 만들기 · 1시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`app.py`의 FastAPI 객체와 `/health` 함수를 읽고 새 주소를 직접 작성합니다.

## 실행 파일

- [app.py](app.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-01\01-create-server
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-01/01-create-server
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 서버는 실행한 Terminal을 켜 두고 http://127.0.0.1:8000/docs 를 엽니다. 일반 Python 프로그램은 실행 후 종료됩니다.

`GET /health`는 `{"status":"ok"}`를 반환합니다. `/docs`에서 Try it out → Execute로도 실행합니다.

### Swagger를 처음 사용한다면

1. 서버 Terminal에 오류가 없는지 확인하고 브라우저에서 http://127.0.0.1:8000/docs 를 엽니다.
2. Swagger는 API 요청을 보내는 연습 화면입니다. 별도 설치 없이 FastAPI가 제공합니다.
3. GET /health 줄을 눌러 펼칩니다.
4. Try it out → Execute를 누릅니다. 이 주소는 입력값이 없습니다.
5. Server response의 Code가 200이고 본문에 status와 ok가 보이면 성공입니다.
6. 다음 챕터의 POST·PUT은 Request body에 JSON을 넣고 같은 순서로 실행합니다. 초록색·파란색 구분보다 메서드와 주소를 먼저 읽습니다.

API를 추가하거나 바꿨다면 파일을 저장하고 서버 오류가 없는지 확인한 뒤 /docs를 새로고침합니다. Swagger 화면을 닫아도 서버는 Terminal에서 계속 실행됩니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `app = FastAPI()` | 요청을 받을 앱을 만듭니다. |
| `@app.get("/health")` | GET 주소와 health 함수를 연결합니다. |

FastAPI()는 앱 객체, @app.get은 주소와 함수의 연결입니다. app:app의 앞 app은 파일, 뒤 app은 객체 이름입니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

GET /hello 함수를 새로 작성해 본인의 인사말을 반환하세요.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../../SETUP.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../02-basic-crud/README.md)
