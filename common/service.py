"""질문 → 실제 LLM → 선택한 Supabase 저장의 흐름입니다."""
import json
from pathlib import Path
from time import perf_counter

from .providers import generate, get_model_id
from .schemas import LogRecord, QuestionInput
from .storage import StorageError, save_log
from .few_shot import format_examples, select_examples

ROOT = Path(__file__).resolve().parents[1]


def build_prompt(request, examples=None):
    try:
        instructions = (ROOT / "data/prompt.txt").read_text(encoding="utf-8-sig").strip()
        defaults = json.loads((ROOT / "data/evidence.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        raise ValueError("data의 프롬프트·자료 파일을 확인하세요.") from None
    if not instructions:
        raise ValueError("data/prompt.txt에 상담 규칙을 입력하세요.")
    if not isinstance(defaults, dict):
        raise ValueError("data/evidence.json은 문의 유형과 자료 문자열을 담은 객체여야 합니다.")
    evidence = defaults.get(request.category) if request.evidence is None else request.evidence
    if not isinstance(evidence, str):
        raise ValueError(f"data/evidence.json의 {request.category} 자료를 문자열로 입력하세요.")
    prompt = f"분류: {request.category}\n자료:\n{evidence or '(제공 자료 없음)'}\n문의:\n{request.question}"
    if request.few_shot:
        if examples is None:
            examples = select_examples(request.category)
        if examples:
            prompt = (
                "[답변 방법 예시]\n" + format_examples(examples)
                + "\n\n[지금 답할 문의]\n" + prompt
            )
    return instructions, prompt, evidence


def answer_question(request):
    if not isinstance(request, QuestionInput):
        raise TypeError("검증된 QuestionInput을 전달하세요.")
    examples = select_examples(request.category) if request.few_shot else []
    instructions, prompt, evidence = build_prompt(request, examples)
    record = LogRecord(question=request.question, category=request.category, provider=request.provider,
                       model=get_model_id(request.provider), evidence=evidence, status="sample")
    started = perf_counter()
    try:
        print("실제 LLM:", request.provider, record.model)
        print("보낸 공통 지시:", instructions, "\n보낸 입력:", prompt)
        mode, model, answer = generate(request.provider, prompt, "", instructions=instructions)
        record.model = model
        record.answer = answer
        record.status = "answered"
    except SystemExit as error:
        record.status = "error"
        record.error_message = str(error)
    record.elapsed_seconds = perf_counter() - started
    payload = record.model_dump(mode="json")
    saved = False
    storage_error = None
    if request.save:
        try:
            save_log(payload)
            saved = True
        except StorageError as error:
            storage_error = str(error)
    return {
        "record": payload, "saved": saved, "save_requested": request.save, "storage_error": storage_error,
        "few_shot": {"requested": request.few_shot, "used_count": len(examples), "examples": examples},
    }
