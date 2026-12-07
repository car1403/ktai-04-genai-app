# 예제 서버는 교과 최상위의 app.py입니다.
from api import api_request
path = "/health"
api_request("GET", path)
