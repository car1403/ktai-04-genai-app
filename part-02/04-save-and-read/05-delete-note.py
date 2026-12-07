# D 삭제: 다른 메모 대신 이 예제에서 새로 만든 메모만 삭제합니다.
from api import get_client
client = get_client()
created = client.table("learning_notes").insert({"title": "삭제 연습", "content": "이 메모만 삭제합니다."}).execute()
note_id = created.data[0]["id"]
result = client.table("learning_notes").delete().eq("id", note_id).execute()
print(result.data)
