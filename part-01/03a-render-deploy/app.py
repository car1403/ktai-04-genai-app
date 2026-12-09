from fastapi import FastAPI

# Render도 이 app 객체를 실행합니다. DB·LLM 키 없이 동작하는 첫 배포용 서버입니다.
app = FastAPI(title="나의 첫 Render 서버")


@app.get("/")
def home():
    # 배포 주소를 바로 열었을 때 보일 내용입니다. 문구를 바꿔 재배포해 봅니다.
    return {"message": "안녕하세요. Render에 배포한 서버입니다."}


@app.get("/health")
def health():
    # Render의 Health Check Path에서도 이 주소를 사용합니다.
    return {"status": "ok"}
