# Part 06 복습 참고: 내 API에 화면을 연결하는 위치와 함수의 역할을 확인합니다.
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
    model_config = ConfigDict(extra="forbid")
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=2000)

    # 입력 앞뒤 공백을 정리하고 비어 있는 제목·내용을 거부합니다.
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




# 없는 ID를 찾은 LookupError를 HTTP 404로 바꿉니다.
@app.exception_handler(LookupError)
def missing_record(request, error):
    return JSONResponse(status_code=404, content={"detail": str(error)})


# DB 요청 실패를 HTTP 503으로 바꿉니다. 빈 조회 결과와 구분합니다.
@app.exception_handler(db.DBError)
def database_error(request, error):
    return JSONResponse(status_code=503, content={"detail": str(error)})




# 질문 API가 받을 값입니다. save는 저장 여부, few_shot은 과거 예제 사용 여부입니다.
class QuestionInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    question: str = Field(min_length=1, max_length=500)
    category: Literal["요금", "배송", "계정"] = "요금"
    provider: Literal["openai", "gemini", "qwen", "kt"] = "openai"
    evidence: str = Field(default="", max_length=4000)
    save: StrictBool = False
    few_shot: StrictBool = False

    # 질문의 앞뒤 공백을 정리하고 공백만 있는 질문을 거부합니다.
    @field_validator("question")
    @classmethod
    def clean_question(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("질문을 입력하세요.")
        return value


# 프롬프트 구성 → 실제 모델 호출 → 대화 묶기 → 선택 저장 → 응답 순서로 처리합니다.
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



# 예제 선택 요청입니다. record_id는 상담 ID, helpful은 선택·해제 값입니다.
class FeedbackInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    record_id: UUID
    helpful: StrictBool


# 이미 받은 대화를 저장 재시도할 때 받는 입력입니다. 같은 ID를 유지합니다.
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


# HTTP의 limit를 받아 대화 목록 함수로 전달합니다. 모델 호출은 없습니다.
@app.get("/api/logs")
def list_chat_logs(limit: int = Query(default=10, ge=1, le=50)):
    return chat_store.list_chats(limit)


# 이미 받은 record를 같은 ID로 저장합니다. 답변을 다시 생성하지 않습니다.
@app.post("/api/logs")
def retry_save(record: ChatRecord):
    return chat_store.save_chat(record.model_dump(mode="json"))


# record_id·helpful을 DB 함수에 전달해 예제 사용 여부를 저장합니다.
@app.post("/api/feedback")
def select_chat_record(request: FeedbackInput):
    return chat_store.select_chat(request.record_id, request.helpful)




# 현재 유형의 선택 예제를 확인합니다. 예제를 읽기만 하고 모델은 호출하지 않습니다.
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
