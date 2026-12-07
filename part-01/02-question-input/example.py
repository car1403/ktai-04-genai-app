# 예제 서버는 교과 최상위의 app.py입니다.
from api import api_request
question = "  이번 달 요금이 왜 늘었나요?  "
payload = {"question": question, "category": "요금"}
api_request("POST", "/api/echo", payload)
