# Part 06 복습 참고: 내 API에 화면을 연결하는 위치와 함수의 역할을 확인합니다.
import os

from dotenv import load_dotenv
from supabase import create_client

# 상위 과정 폴더에 있는 .env를 읽습니다.
load_dotenv()


# DB 요청 실패를 구분하는 예외입니다. app.py가 이를 503 응답으로 바꿉니다.
class DBError(Exception):
    pass


# 과정 최상위 .env의 URL·키로 연결 도구를 만듭니다. 실제 요청은 execute()에서 발생합니다.
def get_client():
    url = os.getenv("SUPABASE_URL", "").strip()
    key = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "").strip()
    if not url or not key:
        raise DBError("04의 .env에 Supabase URL과 서버용 키를 입력하세요.")
    try:
        return create_client(url, key)
    except Exception:
        raise DBError("Supabase 연결 설정을 확인하세요.") from None


def create_note(title, content):
    record = {"title": title, "content": content}
    try:
        rows = get_client().table("learning_notes").insert(record).execute().data
    except Exception:
        raise DBError("메모 생성 요청에 실패했습니다.") from None
    if not rows:
        raise DBError("생성된 메모를 확인하지 못했습니다.")
    return rows[0]


def list_notes(limit=10):
    if type(limit) is not int or not 1 <= limit <= 50:
        raise ValueError("개수는 1~50 사이 정수입니다.")
    try:
        rows = get_client().table("learning_notes").select("*").order("created_at", desc=True).limit(limit).execute().data
    except Exception:
        raise DBError("메모 목록 요청에 실패했습니다.") from None
    return rows or []


def get_note(note_id):
    try:
        rows = get_client().table("learning_notes").select("*").eq("id", str(note_id)).limit(1).execute().data
    except Exception:
        raise DBError("메모 조회 요청에 실패했습니다.") from None
    if not rows:
        raise LookupError("메모가 없습니다.")
    return rows[0]


def update_note(note_id, title, content):
    record = {"title": title, "content": content}
    try:
        rows = get_client().table("learning_notes").update(record).eq("id", str(note_id)).execute().data
    except Exception:
        raise DBError("메모 수정 요청에 실패했습니다.") from None
    if not rows:
        raise LookupError("수정할 메모가 없습니다.")
    return rows[0]


def delete_note(note_id):
    try:
        rows = get_client().table("learning_notes").delete().eq("id", str(note_id)).execute().data
    except Exception:
        raise DBError("메모 삭제 요청에 실패했습니다.") from None
    if not rows:
        raise LookupError("삭제할 메모가 없습니다.")
    return {"deleted": True, "id": str(note_id)}
