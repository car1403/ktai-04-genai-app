"""학습 메모 한 테이블로 Python CRUD와 FastAPI CRUD를 함께 연습합니다."""
from uuid import UUID

from .schemas import NoteInput
from .storage import StorageError
from . import storage

TABLE = "learning_notes"


def create_note(title, content):
    note = NoteInput(title=title, content=content)
    try:
        rows = storage.get_client().table(TABLE).insert(note.model_dump()).execute().data
        if not rows:
            raise StorageError("생성 결과를 확인하지 못했습니다.")
        return rows[0]
    except StorageError:
        raise
    except Exception:
        raise StorageError("메모 생성 실패. Supabase 연결·테이블을 확인하세요.") from None


def list_notes(limit=10):
    if type(limit) is not int or not 1 <= limit <= 50:
        raise ValueError("조회 개수는 1~50 사이 정수입니다.")
    try:
        return storage.get_client().table(TABLE).select("*").order("created_at", desc=True).limit(limit).execute().data or []
    except StorageError:
        raise
    except Exception:
        raise StorageError("메모 목록 조회에 실패했습니다.") from None


def get_note(note_id):
    note_id = str(UUID(str(note_id)))
    try:
        rows = storage.get_client().table(TABLE).select("*").eq("id", note_id).limit(1).execute().data
    except StorageError:
        raise
    except Exception:
        raise StorageError("메모 조회에 실패했습니다.") from None
    if not rows:
        raise LookupError("해당 ID의 메모가 없습니다.")
    return rows[0]


def update_note(note_id, title, content):
    note_id = str(UUID(str(note_id)))
    note = NoteInput(title=title, content=content)
    try:
        rows = storage.get_client().table(TABLE).update(note.model_dump()).eq("id", note_id).execute().data
    except StorageError:
        raise
    except Exception:
        raise StorageError("메모 수정에 실패했습니다.") from None
    if not rows:
        raise LookupError("수정할 ID의 메모가 없습니다.")
    return rows[0]


def delete_note(note_id):
    note_id = str(UUID(str(note_id)))
    try:
        rows = storage.get_client().table(TABLE).delete().eq("id", note_id).execute().data
    except StorageError:
        raise
    except Exception:
        raise StorageError("메모 삭제에 실패했습니다.") from None
    if not rows:
        raise LookupError("삭제할 ID의 메모가 없습니다.")
    return {"deleted": True, "id": note_id}
