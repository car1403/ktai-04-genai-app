"""도움 됨으로 선택한 DB 상담 기록을 few-shot 예시로 사용합니다."""
from .storage import list_good_examples


def select_examples(category):
    return list_good_examples(category)


def format_examples(examples):
    # 과거 자료와 현재 자료를 구분해 예시의 사실을 그대로 쓰지 않게 합니다.
    return "\n\n".join(
        f"예시 {index} · 기록 ID: {item['id']}\n"
        f"과거 질문: {item['question']}\n"
        f"과거 자료: {item['evidence'] or '(제공 자료 없음)'}\n"
        f"과거 답변: {item['answer']}"
        for index, item in enumerate(examples, start=1)
    )
