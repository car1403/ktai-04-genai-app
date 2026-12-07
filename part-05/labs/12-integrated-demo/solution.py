"""실제 모델 응답 → 상담 저장 → 같은 기록 조회를 확인합니다."""
import json
from api import api_request, ROOT

questions = json.loads((ROOT / "data/demo-questions.json").read_text(encoding="utf-8"))
provider = "openai"
question_index = 0
item = questions[question_index]
payload = {"question": item["question"], "category": item["category"],
           "evidence": item["evidence"], "provider": provider, "save": True, "few_shot": True}
print("실행 질문:", item["id"])
result = api_request("POST", "/api/answer", payload)
if "record" in result:
    print("상담 ID:", result["record"]["id"])
    print("저장 여부:", result["saved"])
    print("사용 예시 수:", result["few_shot"]["used_count"])
api_request("GET", "/api/logs?limit=5")
