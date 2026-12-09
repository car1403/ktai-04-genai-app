# my-app 통합 복습 참고: 함수의 역할과 파일 연결을 주석으로 읽어 봅니다.
from db import get_client

client = get_client()
result = client.table("learning_notes").select("*").limit(1).execute()
print(result.data)
