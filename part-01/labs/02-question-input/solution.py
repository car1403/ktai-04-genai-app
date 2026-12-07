# 해설: 정상 질문·공백만 있는 질문·501자 질문을 각각 시험하세요. 정상은 200, 잘못된 입력은 422입니다.
from api import api_request
question = "  이번 달 요금이 왜 늘었나요?  "
payload = {"question": question, "category": "요금"}
api_request("POST", "/api/echo", payload)
