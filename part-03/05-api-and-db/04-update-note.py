from api import api_request
note = api_request("POST", "/notes", {"title": "수정 전", "content": "처음 내용"})
if "id" in note:
    api_request("PUT", "/notes/" + note["id"], {"title": "수정 후", "content": "새 내용"})
