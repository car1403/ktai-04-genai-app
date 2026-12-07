"""Supabase 한 테이블에 상담 기록을 저장합니다. 키는 서버에서만 읽습니다."""
import os
from functools import lru_cache
from pathlib import Path
from uuid import UUID

try:
    from dotenv import load_dotenv
except ImportError:
    pass
else:
    load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=True, encoding="utf-8-sig")

TABLE = "ktai_chat_logs"


class StorageError(Exception):
    pass


@lru_cache(maxsize=1)
def get_client():
    url = os.environ.get("SUPABASE_URL", "").strip()
    key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()
    if not url or not key:
        raise StorageError("최상위 .env에 Supabase URL과 서버용 키를 입력하세요.")
    try:
        from supabase import create_client
        return create_client(url, key)
    except Exception:
        raise StorageError("Supabase 연결 준비에 실패했습니다. 설치와 .env를 확인하세요.") from None


def save_log(record):
    try:
        # 같은 ID로 저장만 재시도하면 행을 중복 생성하지 않습니다.
        client = get_client()
        result = client.table(TABLE).upsert(record, on_conflict="id", ignore_duplicates=True).execute()
        if not result.data:
            result = client.table(TABLE).select("*").eq("id", record["id"]).limit(1).execute()
        if not result.data:
            raise StorageError("저장 결과를 확인하지 못했습니다. 같은 기록 ID로 저장을 재시도하세요.")
        return result.data[0]
    except StorageError:
        raise
    except Exception:
        raise StorageError("Supabase 저장 실패. URL·키·테이블·접근 설정을 확인하세요.") from None


def list_logs(limit=10):
    if type(limit) is not int or not 1 <= limit <= 50:
        raise ValueError("조회 개수는 1~50 사이 정수입니다.")
    try:
        result = get_client().table(TABLE).select("*").order("created_at", desc=True).limit(limit).execute()
        return result.data or []
    except StorageError:
        raise
    except Exception:
        raise StorageError("Supabase 조회 실패. 연결과 테이블을 확인하세요.") from None


def list_good_examples(category):
    """같은 유형의 성공·도움 됨 기록을 최신순으로 최대 두 건 가져옵니다."""
    if category not in ("요금", "배송", "계정"):
        raise ValueError("문의 유형은 요금·배송·계정 중 하나입니다.")
    try:
        result = (
            get_client().table(TABLE)
            .select("id,category,question,evidence,answer,created_at")
            .eq("category", category)
            .eq("status", "answered")
            .eq("helpful", True)
            .order("created_at", desc=True)
            .order("id", desc=True)
            .limit(2)
            .execute()
        )
        return result.data or []
    except StorageError:
        raise
    except Exception:
        raise StorageError("상담 예시 조회 실패. Supabase 연결·테이블·접근 설정을 확인하세요.") from None


def update_feedback(record_id, helpful):
    if type(helpful) is not bool:
        raise ValueError("도움 여부는 True 또는 False입니다.")
    record_id = str(UUID(str(record_id)))
    try:
        result = get_client().table(TABLE).update({"helpful": helpful}).eq("id", record_id).execute()
        if not result.data:
            raise LookupError("저장된 기록을 찾지 못했습니다. 답변 기록을 먼저 저장하세요.")
        return result.data[0]
    except (StorageError, LookupError):
        raise
    except Exception:
        raise StorageError("피드백 저장 실패. Supabase 연결을 확인하세요.") from None
