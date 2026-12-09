# 내가 작성한 my-app을 Render에 배포

[my-app 안내](README.md) · [처음 배포 순서](../RENDER-DEPLOY.md) · [Part 01 첫 서버](../part-01/03a-render-deploy/README.md)

## 1. 내 코드가 실행된 뒤 배포

현재 배포 대상으로 쓸 Python 파일에 실제 함수와 app 객체를 작성해야 합니다. 주석 틀만 있는 app.py는 서버가 아닙니다. 먼저 로컬에서 /health·/docs와 이번 Part의 기능을 확인합니다.

준비 파일: 직접 작성한 app.py·필요한 Python 파일, [requirements.txt](requirements.txt), [.python-version](.python-version), 화면을 연결했다면 web 폴더. [SQL 안내](sql/README.md)의 테이블은 Supabase에서 미리 만듭니다. 배포만으로 SQL은 실행되지 않습니다.

## 2. 폴더에 맞는 설정

| 게시한 구조 | Render Root Directory |
|---|---|
| my-app 안의 파일을 새 개인 저장소 최상위에 정리 | 비워 둠 |
| 04 과정 저장소 안의 my-app을 그대로 사용 | my-app |
| ktai-04-genai-app 폴더를 포함한 묶음 저장소 | ktai-04-genai-app/my-app |

Build Command는 `pip install -r requirements.txt`, Start Command는 `python -m uvicorn app:app --host 0.0.0.0 --port $PORT`, Health Check Path는 /health입니다. .python-version은 선택한 GitHub 저장소 최상위에도 준비합니다. 새 개인 저장소로 정리할 때는 .gitignore와 빈 .env.example도 과정 최상위에서 가져옵니다.

## 3. Part별 환경 변수

| 작성한 기능 | Render Environment에 입력 |
|---|---|
| Part 01 메모리 서버 | 별도 키 없음 |
| Part 03 DB 메모 API | SUPABASE_URL·SUPABASE_SERVICE_ROLE_KEY |
| Part 04 이후 OpenAI | DB 설정과 OPENAI_API_KEY·OPENAI_MODEL |
| Part 04 이후 Gemini | DB 설정과 GEMINI_API_KEY·GEMINI_MODEL |

Render 서비스 → Environment → Add variable에서 Key·Value를 넣고 Save and deploy 등 재배포 옵션으로 적용합니다. Save only는 다음 배포까지 실행 중인 서버에 반영되지 않습니다. [공식 환경 변수 안내](https://render.com/docs/configure-environment-variables)를 참고합니다.

PC의 .env 파일은 Render에 자동 전달되지 않습니다. 현재 코드의 load_dotenv()는 로컬 파일용이며, Render에서는 os.getenv가 서비스 환경 변수를 읽습니다. 실제 .env는 저장소에 올리지 않습니다.

## 4. 모델·데이터·화면의 차이

- Render에서 127.0.0.1은 Render 서버 자신입니다. 내 PC의 Ollama와 자동 연결되지 않습니다. 이 배포 실습에서는 OpenAI 또는 Gemini를 화면에서 선택합니다. Qwen·KT 로컬 모델은 PC 실습에서 사용합니다.
- Part 01의 메모리 메모는 재시작·재배포하면 사라집니다. Part 03 이후 데이터는 외부 Supabase에 저장합니다.
- Part 06 화면의 상대 주소 /notes·/api/*는 배포된 같은 서버를 가리킵니다. JS에 PC의 127.0.0.1 주소를 고정하지 않습니다.
- 이 과정의 API에는 로그인·사용자별 접근 제한이 없습니다. 배포에는 개인 실습용 DB와 연습 데이터를 사용합니다. 실제 업무 데이터·유료 모델을 이용하는 앱을 다른 사람에게 공개 운영하려면 접근 제한을 먼저 추가합니다.

## 5. 배포 후 순서대로 확인

1. /health와 /docs를 엽니다. 초반 my-app은 /가 404여도 이 주소로 확인합니다.
2. DB 기능을 작성했다면 Swagger에서 본인의 연습 메모를 등록·조회합니다.
3. LLM 기능을 작성했다면 제공사를 맞추고 실제 질문 한 건을 보냅니다. 응답과 저장 상태를 확인합니다.
4. Part 06이면 / → /memo → /chat → /history를 이동해 같은 기능을 실행합니다.
5. 코드 수정은 VS Code에서 커밋·Push하고 Render의 배포 성공·커밋을 확인합니다.

배포 URL·Root Directory·환경 변수 이름(값 제외)·실행 결과를 프로젝트 README와 [확인 기록](../project-templates/VERIFICATION.md)에 적습니다.
