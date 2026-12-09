from db import get_client

client = get_client()
record = {"title": "첫 DB 메모", "content": "Python에서 직접 저장"}
result = client.table("learning_notes").insert(record).execute()
print(result.data)
print("다음 조회·수정에 사용할 ID:", result.data[0]["id"])
