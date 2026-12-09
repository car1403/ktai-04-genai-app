from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel
from uuid import UUID, uuid4
from pydantic import Field

app = FastAPI(title="내가 만드는 상담 API")


@app.get("/health")
def health():
    return {"status": "ok"}




class ItemInput(BaseModel):
    name: str


item = None


@app.post("/item", status_code=201)
def create_item(data: ItemInput):
    global item
    item = {"name": data.name}
    return item


@app.get("/item")
def read_item():
    if item is None:
        raise HTTPException(status_code=404, detail="자료가 없습니다.")
    return item


@app.put("/item")
def update_item(data: ItemInput):
    global item
    if item is None:
        raise HTTPException(status_code=404, detail="자료가 없습니다.")
    item = {"name": data.name}
    return item


@app.delete("/item")
def delete_item():
    global item
    if item is None:
        raise HTTPException(status_code=404, detail="자료가 없습니다.")
    item = None
    return {"deleted": True}




class NoteInput(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=2000)


notes = {}


@app.post("/notes", status_code=201)
def create_note(note: NoteInput):
    note_id = str(uuid4())
    record = {"id": note_id, "title": note.title, "content": note.content}
    notes[note_id] = record
    return record


@app.get("/notes")
def list_notes():
    return list(notes.values())


@app.get("/notes/{note_id}")
def get_note(note_id: UUID):
    key = str(note_id)
    if key not in notes:
        raise HTTPException(status_code=404, detail="메모가 없습니다.")
    return notes[key]


@app.put("/notes/{note_id}")
def update_note(note_id: UUID, note: NoteInput):
    key = str(note_id)
    if key not in notes:
        raise HTTPException(status_code=404, detail="메모가 없습니다.")
    notes[key] = {"id": key, "title": note.title, "content": note.content}
    return notes[key]


@app.delete("/notes/{note_id}")
def delete_note(note_id: UUID):
    key = str(note_id)
    if key not in notes:
        raise HTTPException(status_code=404, detail="메모가 없습니다.")
    del notes[key]
    return {"deleted": True, "id": key}
