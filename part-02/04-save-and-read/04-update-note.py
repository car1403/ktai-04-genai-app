# U 수정: eq로 지정한 id의 메모만 바꿉니다.
from api import get_client
client = get_client()
created = client.table("learning_notes").insert({"title": "수정 전", "content": "처음 내용"}).execute()
note_id = created.data[0]["id"]
result = client.table("learning_notes").update({"title": "수정 후", "content": "새 내용"}).eq("id", note_id).execute()
print(result.data)
