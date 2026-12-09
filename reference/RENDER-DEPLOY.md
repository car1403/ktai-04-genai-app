# reference 코드의 Render 배포 설정

[참고 목차](README.md) · [처음 배포 안내](../RENDER-DEPLOY.md) · [DB·LLM 환경 변수](../my-app/RENDER-DEPLOY.md)

## 저장소 구조에 맞는 Root Directory

아래는 GitHub 저장소 최상위가 04 과정 폴더인 경우입니다. reference 전체가 아니라 실행할 폴더 하나를 선택합니다.

| 완성 참고 폴더 | Root Directory | 먼저 확인할 경로 |
|---|---|---|
| 03a-render-deploy | reference/03a-render-deploy | /·/health·/docs |
| 03-memory-notes | reference/03-memory-notes | /health·/docs |
| 09-input-and-errors | reference/09-input-and-errors | /health·/docs |
| 12-history-and-selection | reference/12-history-and-selection | /health·/docs |
| 15-integrated-app | reference/15-integrated-app | /health·/docs |
| 19-web-app | reference/19-web-app | /·/memo·/chat·/history |

각 폴더 안의 파일을 새 개인 저장소 최상위에 복사해 게시했다면 Root Directory는 비워 둡니다. 묶음 저장소에 ktai-04-genai-app 폴더가 들어 있으면 표 경로 앞에 그 폴더명을 붙입니다.

공통 Build Command: `pip install -r requirements.txt`

공통 Start Command: `python -m uvicorn app:app --host 0.0.0.0 --port $PORT`

Health Check Path: /health. 선택한 GitHub 저장소 최상위에 .python-version도 함께 게시합니다.

## 기능별 준비

- 첫 서버·메모리 메모는 키가 필요 없습니다. 메모리 데이터는 재시작 시 없어집니다.
- 09 이후 DB API는 Supabase 테이블과 서버용 환경 변수가 필요합니다.
- 12 이후 LLM은 Render Environment에 OpenAI 또는 Gemini의 키·모델 ID를 추가합니다. PC의 로컬 모델에는 자동 연결되지 않습니다.
- 19의 web 파일은 해당 폴더 아래에 함께 둡니다. 화면은 서버 주소로 엽니다.

실습용 DB와 데이터를 사용합니다. 현재 참고 API에는 로그인·사용자별 접근 제한이 없으므로 실제 데이터가 있는 앱의 공개 운영은 접근 제한을 추가한 뒤 진행합니다. 배포 계정 작업은 자신의 Render Dashboard에서 [단계별 안내](../RENDER-DEPLOY.md)에 따라 진행합니다.
