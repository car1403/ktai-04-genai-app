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
app = FastAPI(title='내가 만드는 상담 API')

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.exception_handler(LookupError)
def missing_record(request, error):
    return JSONResponse(status_code=404, content={'detail': str(error)})

@app.exception_handler(db.DBError)
def database_error(request, error):
    return JSONResponse(status_code=503, content={'detail': str(error)})

class QuestionInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    question: str = Field(min_length=1, max_length=500)
    category: Literal['요금', '배송', '계정'] = '요금'
    provider: Literal['openai', 'gemini', 'qwen', 'kt'] = 'openai'
    evidence: str = Field(default='', max_length=4000)
    save: StrictBool = False

    @field_validator('question')
    @classmethod
    def clean_question(cls, value):
        value = value.strip()
        if not value:
            raise ValueError('질문을 입력하세요.')
        return value

@app.post('/api/answer')
def answer_question(request: QuestionInput):
    prompt = f'한국어로 짧게 답하세요.\n유형: {request.category}\n현재 자료: {request.evidence}\n질문: {request.question}'
    try:
        result = ask_llm(prompt, request.provider)
    except Exception:
        raise HTTPException(status_code=502, detail='모델 요청 실패. 키·모델 ID·연결을 확인하세요.') from None
    record = chat_store.make_record(request.question, result['answer'], request.category, request.provider, result['model'], request.evidence)
    saved = False
    storage_error = None
    if request.save:
        try:
            chat_store.save_chat(record)
            saved = True
        except db.DBError as error:
            storage_error = str(error)
    return {'record': record, 'saved': saved, 'save_requested': request.save, 'storage_error': storage_error}

class FeedbackInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    record_id: UUID
    helpful: StrictBool

class ChatRecord(BaseModel):
    model_config = ConfigDict(extra='forbid')
    id: UUID
    question: str = Field(min_length=1, max_length=500)
    answer: str = Field(min_length=1)
    category: Literal['요금', '배송', '계정']
    provider: Literal['openai', 'gemini', 'qwen', 'kt']
    model: str
    evidence: str = Field(default='', max_length=4000)
    status: Literal['answered'] = 'answered'
    helpful: StrictBool | None = None
    created_at: str

@app.get('/api/logs')
def list_chat_logs(limit: int=Query(default=10, ge=1, le=50)):
    return chat_store.list_chats(limit)

@app.post('/api/logs')
def retry_save(record: ChatRecord):
    return chat_store.save_chat(record.model_dump(mode='json'))

@app.post('/api/feedback')
def select_chat_record(request: FeedbackInput):
    return chat_store.select_chat(request.record_id, request.helpful)
