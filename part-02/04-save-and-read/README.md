# Python으로 메모 CRUD · 4시간

[파트 목차](../README.md) · [연결 랩](../labs/04-save-and-read/README.md)

## 준비

직전 [Supabase 설정](../03-supabase-setup/README.md)을 끝내고 learning_notes·.env·04 가상환경을 준비합니다. **FastAPI 서버는 필요하지 않습니다.** Python이 Supabase에 직접 요청합니다. 실제 모델 호출도 없습니다.

CRUD는 생성(Create)·조회(Read)·수정(Update)·삭제(Delete)입니다. 같은 메모를 ID로 구분하며 제목·내용만 직접 입력합니다. id와 created_at은 DB가 채웁니다.

## 1. 개별 파일부터 실행

각 파일을 열고 04 가상환경의 Run Python File로 실행합니다. 출력은 VS Code Terminal에서, 저장 내용은 Supabase Table Editor에서 확인합니다.

| 순서·파일 | 실제 동작 | 확인할 결과 |
|---|---|---|
| [01-create-note.py](01-create-note.py) | 새 메모 생성 | 행 목록 안에 id·title·content·created_at |
| [02-list-notes.py](02-list-notes.py) | 최근 최대 5개 조회 | 방금 만든 메모. 자료가 없으면 [] |
| [03-get-note.py](03-get-note.py) | 조회용 메모를 새로 만든 뒤 그 ID 조회 | 생성한 메모 한 건 |
| [04-update-note.py](04-update-note.py) | 수정용 메모를 새로 만든 뒤 같은 ID 수정 | 수정 후 제목·내용 |
| [05-delete-note.py](05-delete-note.py) | 삭제용 메모를 새로 만든 뒤 그 메모만 삭제 | 삭제한 행 반환, DB에서는 사라짐 |

각 파일은 독립 실행을 위해 필요한 메모를 스스로 생성합니다. 03·04·05번 파일이 앞 파일의 메모를 자동으로 찾아 수정하는 것은 아닙니다. 실행할 때마다 새 ID가 생기므로 Terminal의 ID를 기준으로 Table Editor와 비교하세요.

## 2. 생성·조회 코드 읽기

```python
client = get_client()
result = client.table("learning_notes").insert(
    {"title": "학습 메모", "content": "CRUD 연습"}
).execute()
note_id = result.data[0]["id"]
```

get_client는 URL·키를 읽어 연결 도구를 준비합니다. table은 사용할 테이블, insert는 보낼 자료, execute는 실제 요청입니다. result.data는 반환된 행 목록입니다. `[0]`은 첫 행, `["id"]`는 그 행의 식별자입니다.

```python
result = client.table("learning_notes").select("*").eq("id", note_id).execute()
```

select의 `*`는 모든 열, eq는 ‘이 열 값이 같은 행’이라는 조건입니다. 여기서는 같은 ID 한 건을 찾습니다.

## 3. 수정·삭제에서 ID 조건 이해

| SDK 명령 | 뜻 |
|---|---|
| insert({...}) | 새 행 추가 |
| select("*") | 행 읽기 |
| update({...}).eq("id", note_id) | 해당 ID의 제목·내용 변경 |
| delete().eq("id", note_id) | 해당 ID 삭제 |

수정·삭제에서는 `.eq("id", note_id)`가 대상을 정합니다. 제공 코드처럼 방금 만든 메모의 ID를 사용합니다. 문자열 ID를 직접 타이핑하기보다 생성 결과를 변수로 이어 쓰면 복사 실수를 줄일 수 있습니다.

## 4. 전체 흐름 실행

[example.py](example.py)는 [common/notes.py](../../common/notes.py)의 공통 함수를 사용합니다. 생성 → 목록 → 상세 → 수정 → 삭제를 한 번에 실행합니다.

마지막에 방금 만든 메모를 삭제하므로 실행 후 Table Editor에 그 ID가 남지 않는 것이 정상입니다. DB에 남는 모습을 보려면 먼저 01-create-note.py만 실행하세요. 같은 함수를 다음 FastAPI 단원에서도 사용합니다.

## 오류와 완료 확인

직접 SDK의 조회 결과가 []이면 일치하는 행이 없는 상태입니다. 공통 get_note 함수는 같은 상황을 LookupError로 알려 줍니다. 이 단원은 HTTP 요청이 아니므로 HTTP 상태 코드가 출력되지 않습니다.

- 목록 조회가 실패하면 .env와 테이블을 확인합니다.
- 수정 후 내용이 그대로라면 Terminal의 ID와 Table Editor의 ID를 비교합니다.
- 전체 예제 후 메모가 안 보이면 마지막 삭제까지 실행했는지 확인합니다.

[연결 랩](../labs/04-save-and-read/README.md)에서 제목·내용을 바꾸고 생성·수정·삭제 결과를 기록합니다.
