# my-app 통합 복습 참고: 함수의 역할과 파일 연결을 주석으로 읽어 봅니다.
from db import get_client

client = get_client()
result = client.table("learning_notes").select("*").order("created_at", desc=True).limit(5).execute()
print("최근 목록:", result.data)
note_id = input("한 건 조회할 ID를 붙여 넣으세요: ").strip()
result = client.table("learning_notes").select("*").eq("id", note_id).execute()
print("한 건 조회:", result.data)
