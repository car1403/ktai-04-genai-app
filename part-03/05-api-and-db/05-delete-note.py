from api import api_request
note = api_request("POST", "/notes", {"title": "삭제 연습", "content": "이 메모만 삭제"})
if "id" in note:
    api_request("DELETE", "/notes/" + note["id"])
