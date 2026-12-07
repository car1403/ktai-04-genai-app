# R 한 건: 지금 만든 메모의 id로 조회합니다.
from api import get_client
client = get_client()
created = client.table("learning_notes").insert({"title": "조회 연습", "content": "id로 찾습니다."}).execute()
note_id = created.data[0]["id"]
result = client.table("learning_notes").select("*").eq("id", note_id).execute()
print(result.data)
