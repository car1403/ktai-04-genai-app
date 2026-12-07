# 예제 서버는 교과 최상위의 app.py입니다.
from api import api_request
payload = {"question": "로그인 비밀번호를 잊었어요.", "category": "계정", "provider": "openai", "save": True}
result = api_request("POST", "/api/answer", payload)
# 실제 답변이 있고 저장만 실패했을 때 저장만 재시도합니다.
if result.get("record") and not result.get("saved") and result.get("storage_error"):
    if input("모델 재호출 없이 같은 기록을 저장할까요? (y/N): ").strip().lower() == "y":
        api_request("POST", "/api/logs", result["record"])
api_request("GET", "/api/logs?limit=5")
