from datetime import datetime, timezone
from uuid import uuid4

from db import DBError, get_client


def make_record(question, answer, category, provider, model, evidence=""):
    return {"id": str(uuid4()), "question": question, "answer": answer,
        "category": category, "provider": provider, "model": model,
        "evidence": evidence, "status": "answered", "helpful": None,
        "created_at": datetime.now(timezone.utc).isoformat()}


def save_chat(record):
    try:
        client = get_client()
        rows = client.table("ktai_chat_logs").upsert(record, on_conflict="id", ignore_duplicates=True).execute().data
        if not rows:
            rows = client.table("ktai_chat_logs").select("*").eq("id", record["id"]).limit(1).execute().data
    except Exception:
        raise DBError("상담 저장 요청에 실패했습니다.") from None
    if not rows:
        raise DBError("상담 저장 결과를 확인하지 못했습니다.")
    return rows[0]



def list_chats(limit=10):
    try:
        rows = get_client().table("ktai_chat_logs").select("*").order("created_at", desc=True).limit(limit).execute().data
    except Exception:
        raise DBError("상담 목록 요청에 실패했습니다.") from None
    return rows or []


def select_chat(record_id, helpful):
    try:
        rows = get_client().table("ktai_chat_logs").update({"helpful": helpful}).eq("id", str(record_id)).execute().data
    except Exception:
        raise DBError("상담 선택 요청에 실패했습니다.") from None
    if not rows:
        raise LookupError("선택할 상담이 없습니다.")
    return rows[0]
