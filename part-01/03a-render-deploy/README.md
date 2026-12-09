# Part 01 마무리 · 첫 FastAPI 서버를 Render에 배포 · 1시간

[Part 목차](../README.md) · [Render 단계별 안내](../../RENDER-DEPLOY.md) · [응용](PRACTICE.md)

Part 01의 서버·CRUD 실습과 my-app 복습을 마친 뒤 진행합니다. **가장 작은 서버를 인터넷 주소로 열어 보는 것**이 목표입니다. 기존 04~19단원 번호는 유지하고 이 배포 실습을 사이에 추가했습니다.

## 만들 프로그램

| 파일 | 역할 |
|---|---|
| [app.py](app.py) | GET / 인사말, GET /health 상태 확인 |
| [requirements.txt](requirements.txt) | 서버 실행에 필요한 두 패키지 |
| [.python-version](.python-version) | Render에서 사용할 Python 계열 지정 |

DB·LLM·웹 HTML 없이 JSON을 반환합니다. app.py의 두 함수를 읽고 인사말을 직접 바꿉니다.

## 먼저 로컬에서 실행

과정 최상위에서 새 Terminal을 엽니다. Git 작업은 VS Code 소스 제어로 진행하고, 아래 명령은 Python 서버를 실행하는 명령입니다.

```powershell
cd part-01\03a-render-deploy
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-01/03a-render-deploy
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

http://127.0.0.1:8000 → /health → /docs 순서로 확인합니다. 이미 이 폴더에 있다면 cd는 생략합니다.

## 배포하기

[Render 단계별 안내](../../RENDER-DEPLOY.md)의 1~7절을 따라갑니다. 처음에는 위 세 파일만 새 개인 저장소의 최상위에 복사해 배포하면 폴더 경로를 단순하게 시작할 수 있습니다. 과정 저장소를 그대로 쓸 때의 Root Directory도 안내에 있습니다.

배포 후에는 Render가 알려 준 실제 HTTPS 주소로 /·/health·/docs를 엽니다. 로컬 127.0.0.1 주소를 다른 사람에게 보내지 않습니다.

## 완료 조건

- [ ] 로컬과 Render의 주소가 각각 열림
- [ ] 배포된 /health에서 status: ok 확인
- [ ] 문구 수정 → VS Code Commit·Push → Render 재배포 → 새 문구 확인
- [ ] GitHub에 파일이 올라간 것과 서버 배포가 완료된 것을 구분함

## 학습 이동

[이전: Part 01 통합 복습](../REVIEW.md) · [배포 실행 기록](REVIEW.md) · [다음: Part 02 Supabase](../../part-02/README.md)
