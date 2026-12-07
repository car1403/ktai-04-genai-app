# FastAPI로 같은 메모 CRUD · 6시간

[파트 목차](../README.md) · [연결 랩](../labs/05-api-and-db/README.md)

## 무엇이 달라지나요?

같은 learning_notes를 사용하되 이번에는 **Python·Swagger → FastAPI → Supabase** 순서입니다. 04 서버를 켜고 Supabase 설정을 유지합니다. LLM은 호출하지 않습니다.

Part 01의 임시 메모 주소는 /practice/notes, 이번 DB 메모 주소는 /notes입니다. 입력은 같은 title·content이며, DB 메모는 서버를 재시작해도 남습니다. 임시 메모가 자동으로 DB로 옮겨지지는 않습니다.

## 1. Swagger에서 생성

http://127.0.0.1:8000/docs 의 **Part 03 · Supabase 메모 CRUD**를 찾습니다. POST /notes → Try it out에서 다음 본문을 넣고 Execute를 누릅니다.

```json
{"title": "API 학습", "content": "FastAPI로 DB에 저장합니다."}
```

정상 상태는 **201**입니다. Response body에서 본인의 id를 복사합니다. Supabase Table Editor에서도 같은 ID가 보이는지 확인합니다.

## 2. 조회

- GET /notes: limit을 5로 두고 실행하면 최근 목록을 봅니다.
- GET /notes/{note_id}: 복사한 실제 ID를 넣고 실행하면 한 건을 봅니다.

정상 상태는 **200**입니다. /notes/{note_id}의 중괄호는 바꿔 넣을 자리를 나타냅니다. Swagger에서는 note_id 입력 칸에 ID 값만 넣습니다.

## 3. 수정

PUT /notes/{note_id} → Try it out에서 같은 ID를 넣고 본문을 바꿉니다.

```json
{"title": "수정한 API 메모", "content": "ID는 유지하고 내용을 바꿉니다."}
```

정상 상태는 200입니다. GET 상세와 Table Editor 새로고침으로 바뀐 내용을 확인합니다. 이번 PUT은 title·content를 둘 다 보냅니다.

## 4. 삭제

DELETE /notes/{note_id}에 **직접 만든 메모의 ID**를 넣습니다. 본문은 없습니다. 200 응답 후 같은 ID를 GET하면 **404**가 나옵니다. 삭제 성공 뒤 대상을 다시 조회했기 때문에 정상적인 확인 결과입니다.

## 5. Python HTTP 예제로 반복

| 파일 | 동작 |
|---|---|
| [01-create-note.py](01-create-note.py) | 생성 |
| [02-list-notes.py](02-list-notes.py) | 목록 |
| [03-get-note.py](03-get-note.py) | 조회용 메모 생성 후 상세 조회 |
| [04-update-note.py](04-update-note.py) | 수정용 메모 생성 후 수정 |
| [05-delete-note.py](05-delete-note.py) | 삭제용 메모 생성 후 삭제 |

파일들은 04 가상환경으로 실행하며 서버는 켜 둡니다. 상세·수정·삭제 파일은 독립 실행용 메모를 스스로 만듭니다. [example.py](example.py)는 전체 CRUD 뒤 같은 ID를 다시 조회해 마지막 404까지 확인합니다. 마지막 404를 서버 고장으로 해석하지 마세요.

## 코드 연결과 오류

[app.py](../../app.py)는 HTTP 요청을 받고 입력을 검사한 뒤 [common/notes.py](../../common/notes.py)의 함수를 호출합니다. 이전 단원과 같은 DB 함수를 재사용합니다.

| 상태 | 뜻 |
|---|---|
| 201 | 생성 성공 |
| 200 | 조회·수정·삭제 성공 |
| 404 | 형식은 맞지만 해당 ID의 메모가 없음 |
| 422 | 잘못된 UUID, 빈 제목, 필수 필드 누락 등 |
| 503 | Supabase 요청 실패. URL·키·테이블·권한 확인 |

[연결 랩](../labs/05-api-and-db/README.md)에서 반복한 뒤 Part 04로 갑니다. 다음에는 별도 상담 테이블에 실제 질문·답변을 저장합니다.
