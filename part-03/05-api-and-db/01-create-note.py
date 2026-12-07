from api import api_request
api_request("POST", "/notes", {"title": "API 학습", "content": "Swagger와 같은 요청입니다."})
