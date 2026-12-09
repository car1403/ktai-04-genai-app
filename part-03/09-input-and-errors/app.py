from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel
from uuid import UUID
from pydantic import Field, ConfigDict, field_validator
import db
from fastapi import Query
from fastapi.responses import JSONResponse
app = FastAPI(title='내가 만드는 상담 API')

@app.get('/health')
def health():
    return {'status': 'ok'}

class NoteInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=2000)

    @field_validator('title', 'content')
    @classmethod
    def clean_text(cls, value):
        value = value.strip()
        if not value:
            raise ValueError('제목과 내용을 입력하세요.')
        return value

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

@app.exception_handler(LookupError)
def missing_record(request, error):
    return JSONResponse(status_code=404, content={'detail': str(error)})

@app.exception_handler(db.DBError)
def database_error(request, error):
    return JSONResponse(status_code=503, content={'detail': str(error)})
