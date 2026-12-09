# 앞 Part의 API는 유지하고 아래에 화면을 보내는 주소를 연결합니다.
from pathlib import Path
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI

app = FastAPI(title="Part 06 화면 이동 연습")


@app.get("/health")
def health():
    return {"status": "ok"}

# 이 파일 옆 web 폴더의 CSS·JavaScript를 /static 주소로 제공합니다.
# __file__을 기준으로 찾으므로 Terminal의 작업 위치가 바뀌어도 경로가 일정합니다.
WEB = Path(__file__).resolve().parent / "web"
app.mount("/static", StaticFiles(directory=WEB), name="static")


# 브라우저에서 /를 열면 HTML을 보냅니다. API의 JSON 응답과 구분합니다.
@app.get("/", include_in_schema=False)
def home():
    return FileResponse(WEB / "index.html")


# 브라우저에서 /about를 열면 HTML을 보냅니다. API의 JSON 응답과 구분합니다.
@app.get("/about", include_in_schema=False)
def about_page():
    return FileResponse(WEB / "about.html")
