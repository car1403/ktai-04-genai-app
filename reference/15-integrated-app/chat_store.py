# my-app 통합 복습 참고: 함수의 역할과 파일 연결을 주석으로 읽어 봅니다.
from datetime import datetime, timezone
from uuid import uuid4

from db import DBError, get_client


# 실제 질문·답변에 Python에서 만든 UUID와 시각을 붙입니다. 아직 예제 선택 전이면 helpful=None입니다.
def make_record(question, answer, category, provider, model, evidence=""):
    return {"id": str(uuid4()), "question": question, "answer": answer,
        "category": category, "provider": provider, "model": model,
        "evidence": evidence, "status": "answered", "helpful": None,
        "created_at": datetime.now(timezone.utc).isoformat()}


# 대화를 저장합니다. 같은 ID 재시도는 기존 행과 예제 선택을 유지하고 새 모델 요청을 만들지 않습니다.
def save_chat(record):
    try:
        client = get_client()
        # 같은 ID가 있으면 덮어쓰지 않습니다. 이전 예제 선택 상태도 유지합니다.
        rows = client.table("ktai_chat_logs").upsert(record, on_conflict="id", ignore_duplicates=True).execute().data
        if not rows:
            rows = client.table("ktai_chat_logs").select("*").eq("id", record["id"]).limit(1).execute().data
    except Exception:
        raise DBError("상담 저장 요청에 실패했습니다.") from None
    if not rows:
        raise DBError("상담 저장 결과를 확인하지 못했습니다.")
    # SDK의 행 목록에서 한 행을 꺼내 반환합니다. 위에서 빈 목록을 먼저 처리했습니다.
    return rows[0]



# 최근 상담 행 목록을 반환합니다. 아직 저장된 데이터가 없으면 []입니다.
def list_chats(limit=10):
    try:
        rows = get_client().table("ktai_chat_logs").select("*").order("created_at", desc=True).limit(limit).execute().data
    except Exception:
        raise DBError("상담 목록 요청에 실패했습니다.") from None
    # 정상 조회의 결과가 비었으면 빈 목록입니다. 요청 실패는 위에서 예외로 구분했습니다.
    return rows or []


# 해당 상담 한 건의 예제 선택 상태만 바꿉니다. True는 선택, False는 해제입니다.
def select_chat(record_id, helpful):
    try:
        rows = get_client().table("ktai_chat_logs").update({"helpful": helpful}).eq("id", str(record_id)).execute().data
    except Exception:
        raise DBError("상담 선택 요청에 실패했습니다.") from None
    if not rows:
        raise LookupError("선택할 상담이 없습니다.")
    # SDK의 행 목록에서 한 행을 꺼내 반환합니다. 위에서 빈 목록을 먼저 처리했습니다.
    return rows[0]
