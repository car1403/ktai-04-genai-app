# FastAPI 첫 실행 · 3시간

[파트 목차](../README.md) · [연결 랩](../labs/01-first-api/README.md)

## 이번에 할 일

서버에 요청을 보내 JSON 응답을 받고, 메모를 생성·조회·수정합니다. Supabase와 LLM 키는 필요하지 않습니다. 메모는 서버의 임시 저장소에만 보관합니다.

FastAPI는 Python 함수를 웹 주소와 연결하는 도구입니다. 서버는 실행된 채로 요청을 기다리고, 브라우저나 Python이 요청하면 연결된 함수를 실행합니다.

## 1. 서버가 켜졌는지 확인

1. [환경 준비](../../SETUP.md)에 따라 04 서버를 실행합니다.
2. 브라우저에서 http://127.0.0.1:8000/health 를 엽니다.
3. status가 ok이고 message가 표시되는지 확인합니다.

```json
{"status": "ok", "message": "FastAPI 서버 실행 중"}
```

[app.py](../../app.py)에서 다음 부분을 찾습니다.

```python
@app.get("/health")
def health():
    return {"status": "ok", "message": "FastAPI 서버 실행 중"}
```

실제 코드에는 Swagger 묶음 이름을 지정하는 tags도 있습니다. `@app.get`은 이 주소의 GET 요청을 아래 함수에 연결합니다. 반환한 Python 딕셔너리가 JSON 응답으로 나갑니다. 이 함수는 DB나 모델을 호출하지 않습니다.

## 2. Swagger에서 실행

http://127.0.0.1:8000/docs 를 엽니다. Swagger는 API 요청을 보내는 실습 화면입니다.

1. **Part 01 · 서버와 입력 검사**에서 GET /health를 펼칩니다.
2. Try it out → Execute를 누릅니다.
3. Server response의 **Code 200**과 **Response body**를 확인합니다. 아래 Responses의 설명용 예시와 구분합니다.

Code는 처리 상태, Response body는 실제 받은 내용입니다. 200은 이번 요청이 성공했다는 뜻입니다.

## 3. Python으로 같은 요청

[example.py](example.py)를 04 가상환경으로 실행합니다. 서버는 계속 켜 둡니다. Terminal에 GET /health 요청, HTTP 200, 같은 JSON이 나오는지 확인합니다.

브라우저와 Python은 서로 다른 요청 도구입니다. 같은 FastAPI 주소에 요청하므로 같은 기능을 실행합니다.

## 4. 메모를 만들고 수정

[메모리 POST·GET·PUT 따라 하기](MEMORY-CRUD.md)로 진행합니다. Swagger로 한 동작씩 확인한 뒤 [memory-crud.py](memory-crud.py)로 같은 흐름을 실행합니다.

**POST 생성 → ID 복사 → GET 조회 → PUT 수정 → GET 재조회** 순서입니다. 서버를 재시작하면 임시 메모는 사라집니다. 다음 Part 02에서는 저장 위치를 Supabase로 바꿉니다.

## 확인과 문제 해결

| 결과 | 확인할 내용 |
|---|---|
| /health와 /docs 열림 | 서버 실행 성공 |
| 200·201 | 조회·수정 성공 / 새 메모 생성 성공 |
| 404 | 주소가 맞는지, 해당 메모가 남아 있는지 |
| 연결 실패 | 서버 Terminal 종료 여부, 8000 포트 |

DB·모델 설정은 아직 필요하지 않습니다. 서버와 요청 주소부터 확인하세요. [연결 랩](../labs/01-first-api/README.md)에서 다른 메모로 반복합니다.
