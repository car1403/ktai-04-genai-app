from db import DBError, get_client


def load_examples(category):
    try:
        rows = (get_client().table("ktai_chat_logs")
            .select("id,category,question,evidence,answer,created_at")
            .eq("category", category).eq("status", "answered").eq("helpful", True)
            .order("created_at", desc=True).order("id", desc=True).limit(2).execute().data)
    except Exception:
        raise DBError("예시 조회 요청에 실패했습니다.") from None
    return rows or []



def format_examples(examples):
    lines = []
    for item in examples:
        lines.append("과거 질문: " + item["question"])
        lines.append("과거 자료: " + item["evidence"])
        lines.append("과거 답변: " + item["answer"])
    return "\n".join(lines)


def build_prompt(question, category, evidence, examples):
    prompt = "한국어로 짧게 답하세요. 예시는 답변 방법만 참고하고 현재 자료와 구분하세요."
    if examples:
        prompt = prompt + "\n[과거 상담 예시]\n" + format_examples(examples)
    prompt = prompt + f"\n[현재 문의]\n유형: {category}\n현재 자료: {evidence}\n질문: {question}"
    return prompt
