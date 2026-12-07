"""저장된 기록의 예시 선택 상태를 바꿉니다. 새 모델 요청은 없습니다."""
from api import api_request

rows = api_request("GET", "/api/logs?limit=10")
if isinstance(rows, list):
    row = next((item for item in rows if item["status"] == "answered"), None)
    if row:
        print("선택할 기록 ID:", row["id"])
        print("질문:", row["question"])
        print("현재 자료:", row["evidence"])
        print("실제 답변:", row["answer"])
        helpful = False  # 예시로 사용하려면 True, 제외하려면 False입니다.
        print("저장할 도움 여부:", helpful)
        if input("이 기록의 선택 상태를 저장하려면 y, 건너뛰려면 Enter: ").strip().lower() == "y":
            api_request("POST", "/api/feedback", {"record_id": row["id"], "helpful": helpful})
        else:
            print("피드백을 변경하지 않았습니다.")
    else:
        print("07번 단원에서 실제 답변을 먼저 저장하세요.")
