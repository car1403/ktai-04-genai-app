"""학생은 작은 요청 모델의 필드와 검증 조건을 읽고 수정합니다."""
from datetime import datetime, timezone
from typing import Literal
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field, StrictBool, field_validator, model_validator

Category = Literal["요금", "배송", "계정"]
Provider = Literal["openai", "gemini", "qwen", "kt"]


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


class EchoInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    question: str = Field(min_length=1, max_length=500)
    category: Category = "요금"

    @field_validator("question")
    @classmethod
    def clean_question(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("질문을 입력하세요.")
        return value


class QuestionInput(EchoInput):
    provider: Provider = "openai"
    evidence: str | None = Field(default=None, max_length=4000)
    save: bool = False  # 저장을 선택하지 않으면 모델 응답만 확인합니다.
    few_shot: StrictBool = False  # Part 05에서 DB의 선택한 상담 기록을 최대 두 건 추가합니다.


class LogRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: UUID = Field(default_factory=uuid4)
    question: str = Field(min_length=1, max_length=500)
    category: Category = "요금"
    provider: str = "sample"
    model: str | None = None
    evidence: str = Field(default="", max_length=4000)
    answer: str | None = None
    status: Literal["answered", "error", "sample"] = "sample"
    error_message: str | None = None
    elapsed_seconds: float | None = Field(default=None, ge=0)
    helpful: StrictBool | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    @model_validator(mode="after")
    def check_result(self):
        if self.status == "answered" and (not self.answer or not self.answer.strip()):
            raise ValueError("성공 기록에는 실제 답변이 필요합니다.")
        if self.status == "error" and (self.answer is not None or not self.error_message):
            raise ValueError("실패 기록에는 답변 대신 오류 안내를 저장합니다.")
        return self


class FeedbackInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    record_id: UUID
    helpful: StrictBool
