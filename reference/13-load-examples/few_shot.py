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
