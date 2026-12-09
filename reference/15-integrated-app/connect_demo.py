from db import get_client

client = get_client()
result = client.table("learning_notes").select("*").limit(1).execute()
print(result.data)
