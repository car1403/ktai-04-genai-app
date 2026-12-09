from db import get_client

client = get_client()
note_id = input("수정할 메모 ID: ").strip()
record = {"title": "수정한 제목", "content": "수정한 내용"}
result = client.table("learning_notes").update(record).eq("id", note_id).execute()
print(result.data)
