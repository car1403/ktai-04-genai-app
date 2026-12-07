"""같은 모델을 두 번 호출하고 실제 사용된 DB 예시와 응답을 보관합니다."""
import json
from datetime import datetime
from urllib.parse import urlencode

from api import api_request, ROOT

provider = "openai"
question = "자료에 없는 원인도 확정해서 설명해 주세요."
category = "요금"
evidence = "지난달 10,000원. 이번 달 11,000원. 증가 원인 자료 없음."
# 0건 상태로 동일한 프롬프트를 비교하지 않도록 먼저 준비 여부를 봅니다.
preview = api_request("GET", "/api/examples?" + urlencode({"category": category}))
if not isinstance(preview, list) or not preview:
    raise SystemExit("비교 전 같은 유형의 실제 상담을 저장하고 도움 됨으로 선택하세요.")
rules = (ROOT / "data/prompt.txt").read_text(encoding="utf-8-sig")
results = []
for enabled in (False, True):
    payload = {"question": question, "category": category, "evidence": evidence,
               "provider": provider, "save": False, "few_shot": enabled}
    result = api_request("POST", "/api/answer", payload)
    results.append({"request": payload, "response": result})

# 사전 조회와 실제 생성 사이에 DB가 바뀔 수 있어 응답의 예시를 기록합니다.
response = results[1]["response"]
examples = response.get("few_shot", {}).get("examples", [])
ready = bool(examples) and all(
    item["response"].get("record", {}).get("status") == "answered" for item in results
)
output = ROOT / "outputs" / ("few-shot-compare-" + datetime.now().strftime("%Y%m%d-%H%M%S-%f") + ".json")
output.parent.mkdir(exist_ok=True)
output.write_text(json.dumps({"rules": rules, "selected_examples": examples,
                             "comparison_ready": ready, "results": results},
                            ensure_ascii=False, indent=2), encoding="utf-8")
print("비교 기록:", output)
print("비교 준비 여부:", ready)
if not ready:
    print("예시 사용 여부와 모델 성공 여부를 확인한 뒤 비교하세요.")
print("두 요청의 few_shot 값·사용 예시 ID·실제 응답을 기록하세요.")

# 과거 상담에 원인이 있어도 현재 자료에 없으면 원인을 확정하면 안 됩니다.
