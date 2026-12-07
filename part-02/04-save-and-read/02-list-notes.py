# R 목록: 최근 메모 다섯 개를 읽습니다.
from api import get_client
client = get_client()
result = client.table("learning_notes").select("*").order("created_at", desc=True).limit(5).execute()
print(result.data)
