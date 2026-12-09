from fastapi import FastAPI

app = FastAPI(title="내가 만드는 상담 API")


@app.get("/health")
def health():
    return {"status": "ok"}
