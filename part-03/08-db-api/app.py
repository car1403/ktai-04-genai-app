from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel
from uuid import UUID
from pydantic import Field
import db
from fastapi import Query
app = FastAPI(title='내가 만드는 상담 API')

@app.get('/health')
def health():
    return {'status': 'ok'}

class NoteInput(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=2000)

@app.post('/notes', status_code=201)
def create_note(note: NoteInput):
    return db.create_note(note.title, note.content)

@app.get('/notes')
def list_notes(limit: int=Query(default=10, ge=1, le=50)):
    return db.list_notes(limit)

@app.get('/notes/{note_id}')
def get_note(note_id: UUID):
    return db.get_note(note_id)

@app.put('/notes/{note_id}')
def update_note(note_id: UUID, note: NoteInput):
    return db.update_note(note_id, note.title, note.content)

@app.delete('/notes/{note_id}')
def delete_note(note_id: UUID):
    return db.delete_note(note_id)
