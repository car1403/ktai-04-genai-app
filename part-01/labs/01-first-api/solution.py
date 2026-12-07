# 해설: /health 응답과 http://127.0.0.1:8000/docs 화면을 확인하세요.
from api import api_request
path = "/health"
api_request("GET", path)
