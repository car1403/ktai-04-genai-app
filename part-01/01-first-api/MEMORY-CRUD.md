# DB 없이 메모 생성·조회·수정하기

[첫 단원](README.md) · [서버 실행](../../SETUP.md#3-서버-실행) · [연결 랩](../labs/01-first-api/README.md)

`/health`를 확인한 뒤 이 실습을 진행합니다. 진짜 HTTP 요청을 보내되, 데이터는 서버의 Python 딕셔너리에 임시로 저장합니다. Supabase 계정과 LLM 키는 아직 필요하지 않습니다.

## 1. 세 가지 요청 이해하기

CRUD는 생성(Create)·조회(Read)·수정(Update)·삭제(Delete)입니다. 여기서는 앞의 세 가지를 먼저 연습합니다. 삭제는 Part 02에서 추가합니다.

| 요청 | 주소 | 하는 일 | 정상 상태 코드 |
|---|---|---|---|
| POST | `/practice/notes` | 새 메모 생성 | 201 |
| GET | `/practice/notes` | 전체 메모 목록 조회 | 200 |
| GET | `/practice/notes/{note_id}` | ID로 메모 한 건 조회 | 200 |
| PUT | `/practice/notes/{note_id}` | 기존 메모의 제목·내용 수정 | 200 |

POST와 PUT은 JSON 본문(body)에 제목과 내용을 담습니다. GET은 본문 없이 조회합니다. `{note_id}`는 실제 메모 ID로 바꿔 넣는 자리입니다.

## 2. Swagger 열기

1. [SETUP](../../SETUP.md)의 명령으로 04 서버를 실행합니다.
2. 브라우저에서 http://127.0.0.1:8000/docs 를 엽니다.
3. **Part 01 · 메모리 메모 연습** 묶음을 찾습니다. 이 실습은 `/practice/notes`로 시작하는 주소만 사용합니다.
4. 원하는 요청을 펼치고 **Try it out → 입력 → Execute** 순서로 실행합니다.

Swagger는 API 요청을 보내고 응답을 확인하는 화면입니다. 실행 후 **Response code**에서 상태 코드를, **Response body**에서 서버가 돌려준 JSON을 확인합니다.

## 3. POST로 메모 만들기

`POST /practice/notes`를 펼치고 Try it out을 누릅니다. Request body의 예시를 다음 내용으로 바꾼 뒤 Execute를 누릅니다.

```json
{
  "title": "첫 API 메모",
  "content": "POST로 메모를 만듭니다."
}
```

정상 응답은 **201**이며 다음처럼 ID가 추가됩니다. 아래 ID는 예시이고 실행할 때마다 달라집니다.

```json
{
  "id": "b8bddae5-ff43-453c-bc0c-cfef08cb0a5a",
  "title": "첫 API 메모",
  "content": "POST로 메모를 만듭니다."
}
```

**본인 응답의 id 값만 복사**합니다. 따옴표는 제외합니다. ID는 서버가 만든 UUID이며 직접 입력해 생성하지 않습니다. POST를 다시 누르면 다른 ID의 메모가 하나 더 생깁니다.

## 4. GET으로 확인하기

1. `GET /practice/notes`에서 Try it out → Execute를 누릅니다. 대괄호 `[]` 안에 메모 목록이 나옵니다. 생성 전에는 빈 목록 `[]`이 정상입니다.
2. `GET /practice/notes/{note_id}`를 엽니다.
3. Try it out을 누르고 note_id 칸에 방금 복사한 ID를 넣습니다.
4. Execute를 눌러 메모 한 건이 나오는지 확인합니다.

GET 요청은 메모를 추가하거나 수정하지 않습니다. 같은 ID를 다시 조회하면 같은 내용이 나옵니다.

## 5. PUT으로 수정하고 다시 조회하기

1. `PUT /practice/notes/{note_id}`를 엽니다.
2. Try it out을 누르고 같은 ID를 note_id에 넣습니다.
3. Request body에 아래 JSON을 넣고 Execute를 누릅니다.

```json
{
  "title": "수정한 API 메모",
  "content": "PUT으로 제목과 내용을 바꿉니다."
}
```

4. **200** 응답에서 ID는 그대로이고 제목·내용만 바뀌었는지 확인합니다.
5. `GET /practice/notes/{note_id}`로 다시 조회합니다. 수정한 값이 나오면 성공입니다.

이번 PUT에서는 제목과 내용을 **둘 다** 보냅니다. 필드 하나를 빼면 422가 나옵니다. 없는 ID를 보내면 새로 만들지 않고 404를 돌려줍니다.

## 6. Python에서도 같은 요청 보내기

[memory-crud.py](memory-crud.py)를 04 가상환경으로 실행합니다. 서버는 계속 켜 둡니다.

**POST → 목록 GET → 상세 GET → PUT → 상세 GET** 순서로 요청과 응답이 출력됩니다. 이 파일을 실행할 때마다 연습 메모가 하나 생성됩니다. 먼저 Swagger로 각 동작을 이해한 뒤 Python 코드와 비교하세요.

서버 구현은 [common/memory_notes.py](../../common/memory_notes.py)에 있습니다.

```python
# 생성할 때 딕셔너리에 넣고
notes[note_id] = record
# 조회할 때 ID로 꺼냅니다.
record = notes.get(str(note_id))
```

`@router.post`, `@router.get`, `@router.put`이 요청을 Python 함수에 연결합니다. `NoteInput`은 제목·내용을 검사합니다. 입력 검사의 자세한 내용은 다음 단원에서 배웁니다.

## 7. 일부러 오류 확인하기

| 시험 | 예상 결과 |
|---|---|
| 제목을 빈 문자열 `""`로 POST | 422: 입력 조건 위반 |
| UUID가 아닌 `abc`를 ID로 조회 | 422: ID 형식 오류 |
| 실제 UUID 형식이지만 저장되지 않은 ID 조회·수정 | 404: 메모 없음 |
| PUT 후 같은 ID GET | ID 유지, 변경한 내용 표시 |

서버를 Ctrl+C로 종료한 뒤 다시 실행하면 메모가 사라집니다. `--reload`로 실행 중 코드를 수정해도 서버가 다시 시작되므로 사라질 수 있습니다. 재시작 후 목록은 `[]`, 이전 ID 조회는 404가 됩니다. 이 연습은 한 서버 프로세스에서 진행합니다.

## Part 02·03과 연결하기

| 비교 | 지금: Part 01 | 나중: Part 02·03 |
|---|---|---|
| 요청 주소 | `/practice/notes` | Part 02는 SDK 직접 연결, Part 03은 `/notes` |
| 저장 위치 | Python 딕셔너리 | Supabase `learning_notes` 테이블 |
| 생성·수정 입력 | title·content | 같은 title·content |
| 서버 재시작 | 저장 내용 사라짐 | DB에 계속 보관 |
| 추가 기능 | POST·GET·PUT | DELETE까지 전체 CRUD |

Part 02에서는 Python으로 DB를 직접 다루고, Part 03에서 같은 요청 흐름을 DB에 연결합니다. [연결 랩](../labs/01-first-api/README.md)에서 다른 메모로 반복해 보세요.
