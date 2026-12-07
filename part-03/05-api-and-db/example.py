from api import api_request
payload = {"title": "API 메모", "content": "Python CRUD를 HTTP로 호출합니다."}
note = api_request("POST", "/notes", payload)
if "id" in note:
    path = "/notes/" + note["id"]
    api_request("GET", "/notes?limit=5")
    api_request("GET", path)
    api_request("PUT", path, {"title": "수정된 API 메모", "content": "수정 완료"})
    api_request("DELETE", path)
    api_request("GET", path)  # 삭제 뒤 404를 확인합니다.
