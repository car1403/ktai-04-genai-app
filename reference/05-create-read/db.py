import os

from dotenv import load_dotenv
from supabase import create_client

# my-app과 reference 양쪽에서 상위의 04 .env를 찾습니다.
load_dotenv()


class DBError(Exception):
    pass


def get_client():
    url = os.getenv("SUPABASE_URL", "").strip()
    key = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "").strip()
    if not url or not key:
        raise DBError("04의 .env에 Supabase URL과 서버용 키를 입력하세요.")
    try:
        return create_client(url, key)
    except Exception:
        raise DBError("Supabase 연결 설정을 확인하세요.") from None
