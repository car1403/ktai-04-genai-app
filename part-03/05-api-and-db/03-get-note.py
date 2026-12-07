from api import api_request
note = api_request("POST", "/notes", {"title": "조회 연습", "content": "ID 사용"})
if "id" in note:
    api_request("GET", "/notes/" + note["id"])
