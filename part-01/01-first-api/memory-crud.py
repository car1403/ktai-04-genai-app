"""서버 실행 후 사용합니다. Supabase·LLM 요청은 없습니다."""
from api import api_request

# 1. 생성: 응답으로 받은 ID를 다음 요청에 사용합니다.
created = api_request("POST", "/practice/notes", {
    "title": "첫 API 메모",
    "content": "POST로 메모를 만듭니다.",
})
if "id" not in created:
    raise SystemExit("생성 실패: 위 응답을 확인하세요.")
note_id = created["id"]

# 2. 조회: 목록과 한 건을 각각 확인합니다.
api_request("GET", "/practice/notes")
api_request("GET", f"/practice/notes/{note_id}")

# 3. 수정: 같은 ID에 제목과 내용을 모두 보냅니다.
api_request("PUT", f"/practice/notes/{note_id}", {
    "title": "수정한 API 메모",
    "content": "PUT으로 제목과 내용을 바꿉니다.",
})
api_request("GET", f"/practice/notes/{note_id}")
