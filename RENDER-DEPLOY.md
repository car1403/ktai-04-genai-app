# 처음부터 따라 하는 Render FastAPI 배포

[첫 배포 실습](part-01/03a-render-deploy/README.md) · [my-app 배포](my-app/RENDER-DEPLOY.md) · [완성 참고 코드 배포](reference/RENDER-DEPLOY.md)

배포는 내 PC에서 실행하던 서버를 Render에서 실행해 인터넷 주소로 접속하는 것입니다. Part 01 끝에서는 작은 인사말 서버로 시작하고, DB·LLM·화면은 뒤 Part를 배운 다음 확장합니다.

## 1. 로컬과 배포 주소 구분

| 위치 | 예시 주소 | 실행하는 컴퓨터 |
|---|---|---|
| 로컬 | http://127.0.0.1:8000 | 내 PC |
| Render | https://내서비스.onrender.com | Render 서버 |

예시의 ‘내서비스’는 실제 주소가 아닙니다. 배포 후 Render가 표시한 주소를 사용합니다. GitHub는 코드를 보관하고 Render는 그 코드를 받아 실행합니다.

## 2. 첫 서버를 개인 GitHub 저장소에 준비

처음에는 아래 세 파일을 새 폴더의 최상위에 놓습니다. [실습 폴더](part-01/03a-render-deploy/README.md)에 원본이 있습니다.

```text
ktai-first-render/
├── app.py
├── requirements.txt
└── .python-version
```

1. 탐색기에서 새 폴더를 만들고 세 파일을 복사합니다. 과정 저장소의 .git은 복사하지 않습니다.
2. VS Code에서 그 새 폴더를 엽니다.
3. 소스 제어 → Initialize Repository를 누릅니다. 처음이면 [VS Code 작성자 설정](project-templates/GIT-SETUP-VSCODE.md)을 합니다.
4. 파일 옆 + → 메시지 입력 → Commit으로 첫 기록을 만듭니다.
5. 브랜치 이름을 main으로 맞추고 명령 팔레트의 Publish to GitHub로 자신의 저장소에 게시합니다.
6. GitHub 저장소에 세 파일이 보이는지 확인합니다. 이후에는 VS Code의 Commit·Push로 보냅니다.

Git Terminal 명령은 사용하지 않습니다. GitHub 인증이 필요하면 화면 안내를 따릅니다. .python-version은 저장소 최상위에서 Python 3.12 계열을 선택합니다. [Render Python 버전 안내](https://render.com/docs/python-version)를 참고합니다.

## 3. Render 로그인과 Web Service 만들기

1. [Render Dashboard](https://dashboard.render.com/)에서 가입·로그인합니다.
2. New → Web Service를 선택합니다. Python 서버이므로 Static Site가 아닙니다.
3. Git Provider 연결에서 GitHub를 연결하고, 방금 만든 개인 저장소를 선택합니다.
4. 저장소가 안 보이면 Render에 그 저장소 접근을 허용했는지 확인합니다.

처음 배포에는 별도 Render DB를 만들지 않습니다. [공식 Web Service 안내](https://render.com/docs/web-services)의 Git Provider 방식을 사용합니다.

## 4. 입력할 배포 설정

앞 절처럼 세 파일이 저장소 최상위에 있는 경우입니다. 이 명령들은 **Render 웹의 입력란**에 넣습니다. 내 PC Terminal에 넣는 명령이 아닙니다.

| 항목 | 입력 |
|---|---|
| Name | 본인의 실습 서비스 이름 |
| Language / Runtime | Python 3 |
| Branch | main 또는 실제 게시한 브랜치 |
| Root Directory | 비워 둠 (저장소 최상위 사용) |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `python -m uvicorn app:app --host 0.0.0.0 --port $PORT` |
| Health Check Path | /health |
| Instance / Compute Plan | 실습에서는 제공되는 Free 선택 |
| Environment | 첫 서버에는 별도 키 입력 없음 |

Free 항목과 사용 조건은 생성 화면에서 확인합니다. [공식 무료 서비스 제한](https://render.com/docs/free)에 따라 사용량·대기 상태 등의 조건이 있습니다.

### Start Command 읽기

- app:app의 앞 app은 app.py, 뒤 app은 FastAPI 객체입니다.
- 0.0.0.0은 Render가 외부 요청을 받을 수 있게 하는 주소입니다.
- $PORT는 Render가 제공하는 포트 값입니다. 그대로 입력합니다.
- 로컬의 127.0.0.1·8000·--reload 설정을 배포 명령에 그대로 옮기지 않습니다.

[FastAPI 공식 배포 예](https://render.com/docs/deploy-fastapi)와 [포트 설정](https://render.com/docs/web-services#port-binding)을 참고해 이 수업의 app.py 이름에 맞춘 설정입니다.

## 5. 과정 저장소를 그대로 연결할 경우

Root Directory는 **선택한 GitHub 저장소 최상위에서의 상대 경로**입니다. C:\ktai 같은 PC 경로가 아닙니다. 입력란이 접혀 있으면 생성 화면의 Advanced 또는 해당 설정을 펼쳐 찾습니다.

| GitHub 저장소 구조 | 첫 배포의 Root Directory |
|---|---|
| 최상위에 app.py가 있는 개인 실습 저장소 | 비워 둠 |
| 최상위에 part-01 등이 있는 04 과정 저장소 | part-01/03a-render-deploy |
| 최상위에 ktai-04-genai-app 폴더가 들어 있는 묶음 저장소 | ktai-04-genai-app/part-01/03a-render-deploy |

Build·Start Command는 위 표와 같습니다. 해당 폴더 안에 app.py와 requirements.txt가 있어야 합니다. .python-version도 선택한 저장소 최상위에 게시합니다. 04 과정 최상위에는 이 파일을 준비해 두었습니다.

Root Directory 밖의 공통 파일 변경은 자동 배포를 바로 일으키지 않을 수 있습니다. 공유 requirements를 바꾸면 배포 폴더의 목록도 맞추고 필요하면 수동 재배포합니다. [공식 하위 폴더 배포 안내](https://render.com/docs/monorepo-support)를 참고합니다.

## 6. 배포 실행과 확인

1. 설정을 읽고 Deploy web service를 누릅니다.
2. Deploys·Logs에서 패키지 설치와 서버 시작을 봅니다.
3. 성공 상태가 되면 서비스의 실제 HTTPS URL을 엽니다.
4. /는 인사말, /health는 status: ok, /docs는 Swagger인지 확인합니다.
5. 저장소·브랜치·Root Directory·URL·배포된 커밋을 기록합니다.

이 실습의 /health는 서버 응답만 확인합니다. 뒤의 DB·LLM 기능이 연결됐다는 뜻은 아니므로, 그 기능은 별도로 실행합니다. [Health Check 설정](https://render.com/docs/health-checks)을 참고합니다.

Free 서비스는 일정 시간 요청이 없으면 쉬고 다음 접속에서 다시 시작하느라 시간이 걸릴 수 있습니다. 메모리 데이터와 서버에 직접 저장한 파일은 재시작·재배포 후 유지되지 않을 수 있습니다. [현재 무료 서비스 조건](https://render.com/docs/free)을 확인합니다.

## 7. 문구를 바꾸고 다시 배포

1. app.py의 인사말을 바꾸고 로컬에서 확인합니다.
2. VS Code 소스 제어에서 + → Commit → Push로 연결된 브랜치에 보냅니다.
3. Auto-Deploy가 On Commit이면 Render가 새 배포를 시작합니다.
4. Deploys에서 최신 커밋과 성공 상태를 보고 페이지를 새로고침합니다.
5. 자동 배포가 꺼져 있으면 Manual Deploy → Deploy latest commit으로 실행합니다.

팀 브랜치에 Push만 하고 배포 대상 main에 아직 합치지 않았다면 main 서비스에는 반영되지 않습니다. [공식 배포·재배포 안내](https://render.com/docs/deploys)를 참고합니다.

## 8. 자주 발생하는 오류

| 보이는 현상 | 확인 |
|---|---|
| requirements.txt를 찾지 못함 | Root Directory와 그 안의 파일 |
| app 모듈·app 객체를 찾지 못함 | 파일 이름, app = FastAPI(), 주석 틀을 실제 작성했는지 |
| 열린 포트를 찾지 못함 | 0.0.0.0과 $PORT를 쓰는 Start Command |
| /가 404 | 해당 코드에 GET /가 있는지. my-app 초반에는 /health·/docs로 확인 |
| 빌드·서버 시작 실패 | Logs의 첫 오류, Python 버전, 패키지 목록 |
| 코드가 바뀌지 않음 | 실제 Push·병합 여부, Branch, 최신 배포 커밋 |
| 처음 접속이 오래 걸림 | Free 서비스 재시작 여부·Logs·성공 상태 |

## 9. my-app과 최종 참고 코드로 확장

직접 작성한 [my-app 배포 안내](my-app/RENDER-DEPLOY.md)와 [reference 설정표](reference/RENDER-DEPLOY.md)를 사용합니다. 로컬 .env는 GitHub에 올리지 않고, 배포 서비스의 Environment에 변수명과 값을 입력해 적용합니다.
