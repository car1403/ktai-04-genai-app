# C 생성: 제목·내용을 저장합니다. id·created_at은 DB가 만듭니다.
from api import get_client
client = get_client()
result = client.table("learning_notes").insert({"title": "Python 학습", "content": "insert로 저장합니다."}).execute()
print(result.data)
