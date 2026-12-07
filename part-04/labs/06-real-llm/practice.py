from api import api_request
provider = "openai"
question = "이번 달 요금이 왜 늘었나요?"
payload = {"question": question, "category": "요금", "provider": provider, "save": False}
api_request("POST", "/api/answer", payload)
