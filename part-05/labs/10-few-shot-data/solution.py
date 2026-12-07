"""선택한 상담 기록 조회 후 실제 LLM을 한 번 호출합니다."""
from urllib.parse import urlencode
from api import api_request

provider = "openai"  # 01~03에서 연결한 제공사로 바꿉니다.
category = "요금"
question = "이번 달 요금이 왜 올랐나요?"
examples = api_request("GET", "/api/examples?" + urlencode({"category": category}))
if isinstance(examples, list):
    print("조회한 선택한 상담 기록:", len(examples), "건")
payload = {
    "question": question, "category": category, "provider": provider,
    "evidence": "지난달 10,000원. 이번 달 11,000원. 증가 원인 자료 없음.",
    "save": False, "few_shot": True,
}
result = api_request("POST", "/api/answer", payload)
if "few_shot" in result:
    print("실제 사용한 예시 수:", result["few_shot"]["used_count"])

# 요청에 넣은 evidence와 응답의 사용 예시 ID를 확인합니다.
