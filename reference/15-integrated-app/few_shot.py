# my-app 통합 복습 참고: 함수의 역할과 파일 연결을 주석으로 읽어 봅니다.
from db import DBError, get_client


# 같은 유형의 answered·helpful=True 대화를 최근순 최대 두 건 가져옵니다. 실패와 0건은 구분합니다.
def load_examples(category):
    try:
        rows = (get_client().table("ktai_chat_logs")
            .select("id,category,question,evidence,answer,created_at")
            .eq("category", category).eq("status", "answered").eq("helpful", True)
            .order("created_at", desc=True).order("id", desc=True).limit(2).execute().data)
    except Exception:
        raise DBError("예시 조회 요청에 실패했습니다.") from None
    # 정상 조회의 결과가 비었으면 빈 목록입니다. 요청 실패는 위에서 예외로 구분했습니다.
    return rows or []



# 반복문으로 과거 질문·자료·답변을 모으고 줄바꿈으로 연결합니다.
def format_examples(examples):
    lines = []
    for item in examples:
        lines.append("과거 질문: " + item["question"])
        lines.append("과거 자료: " + item["evidence"])
        lines.append("과거 답변: " + item["answer"])
    # 리스트의 문자열 사이에 실제 줄바꿈을 넣어 하나의 프롬프트로 만듭니다.
    return "\n".join(lines)


# 과거 예제 영역과 현재 문의 영역을 구분합니다. 예제가 없어도 현재 질문은 구성합니다.
def build_prompt(question, category, evidence, examples):
    prompt = "한국어로 짧게 답하세요. 예시는 답변 방법만 참고하고 현재 자료와 구분하세요."
    if examples:
        prompt = prompt + "\n[과거 상담 예시]\n" + format_examples(examples)
    prompt = prompt + f"\n[현재 문의]\n유형: {category}\n현재 자료: {evidence}\n질문: {question}"
    return prompt
