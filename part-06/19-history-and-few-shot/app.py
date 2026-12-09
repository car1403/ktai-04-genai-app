# 앞 Part의 API는 유지하고 아래에 화면을 보내는 주소를 연결합니다.
from pathlib import Path
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel
from uuid import UUID
from pydantic import Field, ConfigDict, field_validator
import db
from fastapi import Query
from fastapi.responses import JSONResponse
from typing import Literal
from pydantic import StrictBool
from llm import ask_llm
import chat_store
import few_shot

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
    model_config = ConfigDict(extra="forbid")
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=2000)

    @field_validator("title", "content")
    @classmethod
    def clean_text(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("제목과 내용을 입력하세요.")
        return value




@app.post("/notes", status_code=201)
def create_note(note: NoteInput):
    return db.create_note(note.title, note.content)


@app.get("/notes")
def list_notes(limit: int = Query(default=10, ge=1, le=50)):
    return db.list_notes(limit)


@app.get("/notes/{note_id}")
def get_note(note_id: UUID):
    return db.get_note(note_id)


@app.put("/notes/{note_id}")
def update_note(note_id: UUID, note: NoteInput):
    return db.update_note(note_id, note.title, note.content)


@app.delete("/notes/{note_id}")
def delete_note(note_id: UUID):
    return db.delete_note(note_id)




@app.exception_handler(LookupError)
def missing_record(request, error):
    return JSONResponse(status_code=404, content={"detail": str(error)})


@app.exception_handler(db.DBError)
def database_error(request, error):
    return JSONResponse(status_code=503, content={"detail": str(error)})




class QuestionInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    question: str = Field(min_length=1, max_length=500)
    category: Literal["요금", "배송", "계정"] = "요금"
    provider: Literal["openai", "gemini", "qwen", "kt"] = "openai"
    evidence: str = Field(default="", max_length=4000)
    save: StrictBool = False
    few_shot: StrictBool = False

    @field_validator("question")
    @classmethod
    def clean_question(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("질문을 입력하세요.")
        return value


@app.post("/api/answer")
def answer_question(request: QuestionInput):
    examples = []
    if request.few_shot:
        examples = few_shot.load_examples(request.category)
    prompt = few_shot.build_prompt(request.question, request.category, request.evidence, examples)
    try:
        result = ask_llm(prompt, request.provider)
    except Exception:
        raise HTTPException(status_code=502, detail="모델 요청 실패. 키·모델 ID·연결을 확인하세요.") from None
    record = chat_store.make_record(request.question, result["answer"], request.category,
                                   request.provider, result["model"], request.evidence)
    saved = False
    storage_error = None
    if request.save:
        try:
            chat_store.save_chat(record)
            saved = True
        except db.DBError as error:
            storage_error = str(error)
    return {"record": record, "saved": saved, "save_requested": request.save,
            "storage_error": storage_error,
            "few_shot": {"requested": request.few_shot, "used_count": len(examples), "examples": examples}}



class FeedbackInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    record_id: UUID
    helpful: StrictBool


class ChatRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: UUID
    question: str = Field(min_length=1, max_length=500)
    answer: str = Field(min_length=1)
    category: Literal["요금", "배송", "계정"]
    provider: Literal["openai", "gemini", "qwen", "kt"]
    model: str
    evidence: str = Field(default="", max_length=4000)
    status: Literal["answered"] = "answered"
    helpful: StrictBool | None = None
    created_at: str


@app.get("/api/logs")
def list_chat_logs(limit: int = Query(default=10, ge=1, le=50)):
    return chat_store.list_chats(limit)


@app.post("/api/logs")
def retry_save(record: ChatRecord):
    return chat_store.save_chat(record.model_dump(mode="json"))


@app.post("/api/feedback")
def select_chat_record(request: FeedbackInput):
    return chat_store.select_chat(request.record_id, request.helpful)




@app.get("/api/examples")
def list_examples(category: Literal["요금", "배송", "계정"] = "요금"):
    return few_shot.load_examples(category)

# 이 파일 옆 web 폴더의 CSS·JavaScript를 /static 주소로 제공합니다.
# __file__을 기준으로 찾으므로 Terminal의 작업 위치가 바뀌어도 경로가 일정합니다.
WEB = Path(__file__).resolve().parent / "web"
app.mount("/static", StaticFiles(directory=WEB), name="static")


# 브라우저에서 /를 열면 HTML을 보냅니다. API의 JSON 응답과 구분합니다.
@app.get("/", include_in_schema=False)
def home():
    return FileResponse(WEB / "index.html")


# 브라우저에서 /memo를 열면 HTML을 보냅니다. API의 JSON 응답과 구분합니다.
@app.get("/memo", include_in_schema=False)
def memo_page():
    return FileResponse(WEB / "memo.html")


# 브라우저에서 /chat를 열면 HTML을 보냅니다. API의 JSON 응답과 구분합니다.
@app.get("/chat", include_in_schema=False)
def chat_page():
    return FileResponse(WEB / "chat.html")


# 브라우저에서 /history를 열면 HTML을 보냅니다. API의 JSON 응답과 구분합니다.
@app.get("/history", include_in_schema=False)
def history_page():
    return FileResponse(WEB / "history.html")
