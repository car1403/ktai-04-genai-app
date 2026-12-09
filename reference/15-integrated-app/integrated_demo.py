# my-app 통합 복습 참고: 함수의 역할과 파일 연결을 주석으로 읽어 봅니다.
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError

payload = {"question": "이번 달 요금을 안내해 주세요.", "category": "요금",
           "provider": "openai", "evidence": "이번 달 총액은 35,000원입니다.",
           "save": True, "few_shot": True}
body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
request = Request("http://127.0.0.1:8000/api/answer", data=body,
                  headers={"Content-Type": "application/json"}, method="POST")
try:
    with urlopen(request, timeout=240) as response:
        result = json.load(response)
    print(json.dumps(result, ensure_ascii=False, indent=2))
except HTTPError as error:
    print("API 오류:", error.code, error.read().decode("utf-8"))
except OSError:
    print("내 app.py 서버가 실행 중인지 확인하세요.")
