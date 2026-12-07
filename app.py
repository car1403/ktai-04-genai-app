"""교과 최상위에서 python -m uvicorn app:app --reload 로 실행합니다."""
from pathlib import Path
from uuid import UUID

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, JSONResponse

from common.schemas import Category, EchoInput, FeedbackInput, LogRecord, QuestionInput, NoteInput
from common.notes import create_note, list_notes, get_note, update_note, delete_note
from common.service import answer_question
from common.storage import StorageError, list_logs, save_log, update_feedback
from common.memory_notes import router as memory_notes_router
from common.few_shot import select_examples

app = FastAPI(title="04 · Supabase AI 상담 실습")
app.include_router(memory_notes_router)
ROOT = Path(__file__).resolve().parent


@app.exception_handler(StorageError)
def storage_error(request, error):
    return JSONResponse(status_code=503, content={"detail": str(error)})


@app.exception_handler(LookupError)
def missing_record(request, error):
    return JSONResponse(status_code=404, content={"detail": str(error)})


@app.post("/notes", status_code=201, tags=["Part 03 · Supabase 메모 CRUD"])
def add_note(note: NoteInput):
    return create_note(note.title, note.content)


@app.get("/notes", tags=["Part 03 · Supabase 메모 CRUD"])
def notes(limit: int = Query(default=10, ge=1, le=50)):
    return list_notes(limit)


@app.get("/notes/{note_id}", tags=["Part 03 · Supabase 메모 CRUD"])
def note_detail(note_id: UUID):
    return get_note(note_id)


@app.put("/notes/{note_id}", tags=["Part 03 · Supabase 메모 CRUD"])
def edit_note(note_id: UUID, note: NoteInput):
    return update_note(note_id, note.title, note.content)


@app.delete("/notes/{note_id}", tags=["Part 03 · Supabase 메모 CRUD"])
def remove_note(note_id: UUID):
    return delete_note(note_id)


@app.get("/health", tags=["Part 01 · 서버와 입력 검사"])
def health():
    return {"status": "ok", "message": "FastAPI 서버 실행 중"}


@app.get("/", include_in_schema=False)
def page():
    return FileResponse(ROOT / "web/index.html")


@app.post("/api/echo", tags=["Part 01 · 서버와 입력 검사"])
def echo(request: EchoInput):
    return {"question": request.question, "category": request.category}


@app.post("/api/answer", tags=["Part 04·05 · 실제 LLM 상담"])
def answer(request: QuestionInput):
    try:
        result = answer_question(request)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from None
    if result["record"]["status"] == "error":
        return JSONResponse(status_code=502, content=result)
    return result


@app.get("/api/logs", tags=["Part 04 · 대화 저장과 피드백"])
def logs(limit: int = Query(default=10, ge=1, le=50)):
    try:
        return list_logs(limit)
    except StorageError as error:
        raise HTTPException(status_code=503, detail=str(error)) from None


@app.post("/api/logs", tags=["Part 04 · 대화 저장과 피드백"])
def save_record(record: LogRecord):
    try:
        return save_log(record.model_dump(mode="json"))
    except StorageError as error:
        raise HTTPException(status_code=503, detail=str(error)) from None


@app.post("/api/feedback", tags=["Part 04 · 대화 저장과 피드백"])
def feedback(request: FeedbackInput):
    try:
        return update_feedback(request.record_id, request.helpful)
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error)) from None
    except StorageError as error:
        raise HTTPException(status_code=503, detail=str(error)) from None


@app.get("/api/examples", tags=["Part 05 · 선택한 상담 기록 재활용"])
def examples(category: Category = Query(default="요금")):
    return select_examples(category)
