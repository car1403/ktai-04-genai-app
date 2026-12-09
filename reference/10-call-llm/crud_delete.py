from db import get_client

client = get_client()
note_id = input("본인이 만든 삭제 대상 ID: ").strip()
result = client.table("learning_notes").delete().eq("id", note_id).execute()
print("삭제한 행:", result.data)
result = client.table("learning_notes").select("*").eq("id", note_id).execute()
print("삭제 후 조회:", result.data)
