# my-app 통합 복습 참고: 함수의 역할과 파일 연결을 주석으로 읽어 봅니다.
from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel
from uuid import UUID, uuid4
from pydantic import Field

app = FastAPI(title="내가 만드는 상담 API")


# 서버가 요청을 받을 수 있는지 확인합니다. DB나 모델은 호출하지 않습니다.
@app.get("/health")
def health():
    return {"status": "ok"}




# 단일 자료 요청의 필드를 정합니다. HTTP 본문의 name을 받습니다.
class ItemInput(BaseModel):
    name: str


item = None


# 요청값으로 단일 자료를 만듭니다. global은 바깥의 item 변수를 바꾸기 위해 씁니다.
@app.post("/item", status_code=201)
def create_item(data: ItemInput):
    global item
    item = {"name": data.name}
    return item


# 현재 단일 자료를 반환합니다. 없으면 404로 알립니다.
@app.get("/item")
def read_item():
    if item is None:
        raise HTTPException(status_code=404, detail="자료가 없습니다.")
    return item


# 단일 자료의 값을 교체합니다. 자료가 없는 경우와 구분합니다.
@app.put("/item")
def update_item(data: ItemInput):
    global item
    if item is None:
        raise HTTPException(status_code=404, detail="자료가 없습니다.")
    item = {"name": data.name}
    return item


# 단일 자료를 비웁니다. 다음 조회는 자료 없음으로 처리합니다.
@app.delete("/item")
def delete_item():
    global item
    if item is None:
        raise HTTPException(status_code=404, detail="자료가 없습니다.")
    item = None
    return {"deleted": True}




# 메모 요청의 title·content를 정의하고 입력 조건을 정합니다.
class NoteInput(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=2000)


notes = {}


# HTTP 입력으로 메모 등록를 처리합니다. 내 db.py 함수를 호출하고 반환값을 JSON으로 응답합니다.
@app.post("/notes", status_code=201)
def create_note(note: NoteInput):
    note_id = str(uuid4())
    record = {"id": note_id, "title": note.title, "content": note.content}
    notes[note_id] = record
    return record


# HTTP 입력으로 메모 목록 조회를 처리합니다. 내 db.py 함수를 호출하고 반환값을 JSON으로 응답합니다.
@app.get("/notes")
def list_notes():
    return list(notes.values())


# HTTP 입력으로 메모 상세 조회를 처리합니다. 내 db.py 함수를 호출하고 반환값을 JSON으로 응답합니다.
@app.get("/notes/{note_id}")
def get_note(note_id: UUID):
    key = str(note_id)
    if key not in notes:
        raise HTTPException(status_code=404, detail="메모가 없습니다.")
    return notes[key]


# HTTP 입력으로 메모 수정를 처리합니다. 내 db.py 함수를 호출하고 반환값을 JSON으로 응답합니다.
@app.put("/notes/{note_id}")
def update_note(note_id: UUID, note: NoteInput):
    key = str(note_id)
    if key not in notes:
        raise HTTPException(status_code=404, detail="메모가 없습니다.")
    notes[key] = {"id": key, "title": note.title, "content": note.content}
    return notes[key]


# HTTP 입력으로 메모 삭제를 처리합니다. 내 db.py 함수를 호출하고 반환값을 JSON으로 응답합니다.
@app.delete("/notes/{note_id}")
def delete_note(note_id: UUID):
    key = str(note_id)
    if key not in notes:
        raise HTTPException(status_code=404, detail="메모가 없습니다.")
    del notes[key]
    return {"deleted": True, "id": key}
