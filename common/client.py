"""실습 파일에서 로컬 FastAPI 서버를 호출하는 준비 코드입니다."""
import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def api_request(method, path, payload=None):
    body = None if payload is None else json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = Request("http://127.0.0.1:8000" + path, data=body,
                      headers={"Content-Type": "application/json"}, method=method)
    print("요청:", method, path, payload)
    try:
        with urlopen(request, timeout=240) as response:
            result = json.load(response)
            print("HTTP:", response.status)
    except HTTPError as error:
        try:
            result = json.load(error)
        except (ValueError, UnicodeError):
            result = {"error": "서버 응답을 읽지 못했습니다."}
        print("HTTP:", error.code)
    except (URLError, TimeoutError, OSError):
        raise SystemExit("로컬 서버에 연결하지 못했습니다. 최상위에서 uvicorn을 실행했는지 확인하세요.") from None
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return result
