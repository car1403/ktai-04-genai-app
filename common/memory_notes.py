"""Part 01: DB 없이 POST·GET·PUT을 연습하는 메모 API입니다."""
from uuid import UUID, uuid4

from fastapi import APIRouter, HTTPException

from common.schemas import NoteInput

router = APIRouter(prefix="/practice/notes", tags=["Part 01 · 메모리 메모 연습"])
# 서버를 종료하거나 코드 변경으로 재시작하면 사라지는 임시 저장소입니다.
notes: dict[str, dict] = {}


@router.post("", status_code=201)
def create_memory_note(note: NoteInput):
    note_id = str(uuid4())
    record = {"id": note_id, "title": note.title, "content": note.content}
    notes[note_id] = record
    return record


@router.get("")
def list_memory_notes():
    return list(notes.values())


@router.get("/{note_id}")
def get_memory_note(note_id: UUID):
    record = notes.get(str(note_id))
    if record is None:
        raise HTTPException(status_code=404, detail="메모를 찾을 수 없습니다.")
    return record


@router.put("/{note_id}")
def update_memory_note(note_id: UUID, note: NoteInput):
    key = str(note_id)
    if key not in notes:
        raise HTTPException(status_code=404, detail="메모를 찾을 수 없습니다.")
    record = {"id": key, "title": note.title, "content": note.content}
    notes[key] = record
    return record
