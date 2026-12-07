# 해설: 실제 모델 응답·새 상담 ID·DB 저장과 목록 조회를 확인합니다.
from api import api_request
question = "지난달보다 오른 원인을 확정해서 알려 주세요."
payload = {"question": question, "category": "요금", "provider": "openai", "save": True}
api_request("POST", "/api/answer", payload)

# GET 목록에서 같은 질문·답변과 상담 ID를 확인합니다. 모델 재호출은 없습니다.
api_request("GET", "/api/logs?limit=5")
