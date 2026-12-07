# 해설: 준비된 모델 하나에서 실제 답변과 record.model을 확인하세요. saved는 False입니다.
from api import api_request
provider = "openai"
question = "이번 달 요금이 얼마나 늘었나요?"
payload = {"question": question, "category": "요금", "provider": provider, "save": False}
api_request("POST", "/api/answer", payload)
