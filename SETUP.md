# 04 환경과 실행 준비

[전체 목차](README.md) · [단원별 준비 확인](COURSE-DETAILS.md)

## 1. 04 폴더 열기

VS Code에서 **파일 → 폴더 열기**로 `ktai-04-genai-app`을 엽니다. 왼쪽 파일 목록에 app.py·requirements.txt·.env.example·part-01 폴더가 보여야 합니다. 이 문서에서 ‘04 폴더’는 이 위치입니다.

**터미널 → 새 터미널**을 엽니다. 아래 설치·서버 명령은 모두 이 폴더에서 실행합니다. requirements.txt를 찾을 수 없다는 오류가 나면 현재 폴더부터 확인합니다.

## 2. Python 가상환경 만들기

가상환경은 이번 과정에서 사용할 Python 패키지를 모아 두는 폴더입니다. 01~03에서 설치한 Python을 사용하되 04 폴더에 .venv를 새로 만듭니다.

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

macOS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

첫 줄은 한 번만 실행하면 됩니다. 설치가 끝나고 입력할 수 있는 프롬프트가 돌아오면 다음으로 갑니다. 이미 04의 .venv가 있으면 두 번째 줄로 패키지만 설치·갱신합니다.

### VS Code가 같은 Python을 쓰게 하기

1. Windows는 Ctrl+Shift+P, macOS는 Cmd+Shift+P를 누릅니다.
2. **Python: Select Interpreter**를 검색해 선택합니다.
3. 04 폴더의 .venv를 선택합니다. 목록에 없으면 직접 경로를 지정합니다.
4. Windows는 `.venv/Scripts/python.exe`, macOS는 `.venv/bin/python`입니다.
5. 예제 .py 파일을 열고 **Run Python File**로 실행합니다. Terminal에 출력되는지 확인합니다.

설치할 때 쓴 Python과 예제를 실행하는 Python이 같아야 합니다. 아래 명령은 Python 경로를 직접 지정하므로 가상환경 활성화 명령은 따로 필요하지 않습니다.

## 3. 서버 실행

Part 01·03의 HTTP 실습과 Part 04·05의 상담 API에서 사용합니다. Supabase를 Python SDK로 직접 다루는 03·04번 단원은 서버 없이 실행할 수 있습니다.

04 폴더의 Terminal에서 실행합니다.

Windows:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1
```

macOS:

```bash
.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1
```

`app:app`의 앞 app은 app.py 파일, 뒤 app은 그 안의 FastAPI 객체 이름입니다. `--reload`는 Python 코드를 수정하면 서버를 다시 시작합니다. 서버 Terminal은 요청을 기다리므로 계속 켜 둡니다. 다른 명령은 새 Terminal을 열어 실행합니다.

| 브라우저 주소 | 확인할 것 |
|---|---|
| http://127.0.0.1:8000/health | status가 ok인 JSON |
| http://127.0.0.1:8000/docs | Swagger API 실습 화면 |
| http://127.0.0.1:8000 | Part 04부터 사용할 상담 화면 |

종료할 때는 서버 Terminal에서 Ctrl+C를 누릅니다. 다시 시작하려면 같은 명령을 실행합니다. 두 번째 서버를 같은 포트에 동시에 켜지 않습니다.

Part 01의 메모 실습은 `/practice/notes`, Part 03의 DB 메모는 `/notes`입니다. [메모리 POST·GET·PUT](part-01/01-first-api/MEMORY-CRUD.md)을 먼저 진행합니다. /health가 성공해도 DB·모델 연결은 아직 확인한 것이 아닙니다.

## 4. .env 만들기

04 폴더의 `.env.example`을 복사해 `.env`로 이름을 바꿉니다. app.py와 같은 위치입니다. Windows에서 `.env.txt`가 되지 않도록 확인합니다.

| 학습 시점 | 채울 값 |
|---|---|
| Part 01 | 모두 비워도 가능 |
| Part 02 · 03번 단원 | SUPABASE_URL·SUPABASE_SERVICE_ROLE_KEY |
| Part 03 | Part 02의 DB 설정을 유지하고 서버 실행 |
| Part 04 · 06번 단원 | 사용할 모델 하나의 설정 |
| Part 05 | 같은 DB·모델 설정을 이어 사용 |

실제 값은 .env에만 넣습니다. .env.example은 빈 양식으로 둡니다. .env를 저장한 뒤 Python 파일을 새로 실행하고, FastAPI가 켜져 있었다면 종료·재시작합니다.

## 5. Supabase 준비 · Part 02부터

처음 사용하는 경우 **[가입·로그인부터 따라 하는 Supabase 안내](part-02/03-supabase-setup/README.md)**를 순서대로 진행합니다. 이 안내에 프로젝트 입력값, URL·Secret key 복사 위치, 테이블 생성, 실제 저장 확인이 들어 있습니다.

1. Dashboard 가입·로그인 → 개인 조직·프로젝트 생성
2. SQL Editor에서 [schema.sql](data/schema.sql) 전체 실행
3. Table Editor에서 public의 learning_notes·ktai_chat_logs 확인
4. [check_setup.sql](data/check_setup.sql)을 블록별로 실행해 열·기본값·행 개수 확인
5. 같은 프로젝트의 URL·Secret key를 .env에 입력
6. Python 목록 조회 → 메모 생성 → Table Editor에서 같은 ID 확인

Secret key는 Settings → API Keys에서 확인합니다. 새 키는 `sb_secret_`로 시작하며 수업의 변수명 `SUPABASE_SERVICE_ROLE_KEY`에 넣습니다. DB 비밀번호·Publishable key는 이 자리에 넣지 않습니다. 상세 설명은 위 Supabase 안내를 사용합니다.

Part 05는 같은 ktai_chat_logs를 사용합니다. 저장된 기록을 도움 됨으로 선택한 뒤 GET /api/examples로 예시를 조회합니다. few_shot=true이면 save=false여도 예시 조회를 위해 DB 연결이 필요합니다.

## 6. 실제 모델 준비 · Part 04부터

01~03에서 연결에 성공한 모델 하나를 먼저 사용합니다. 아래 표에서 본인이 사용할 행만 채웁니다. 모델 ID와 키는 이전 과정에서 실제 사용한 값을 사용합니다.

| provider | .env 설정 |
|---|---|
| openai | OPENAI_API_KEY·OPENAI_MODEL |
| gemini | GEMINI_API_KEY·GEMINI_MODEL |
| qwen | OLLAMA_PORT. 앞 과정의 Qwen 모델이 실행 가능한 상태 |
| kt | OLLAMA_PORT. 앞 과정의 KT 모델이 실행 가능한 상태 |

Python 예제의 provider 또는 웹의 모델 선택도 같은 제공사로 맞춥니다. 먼저 save=false·few_shot=false로 실제 답변을 확인하고 저장·예시 기능을 차례로 켭니다. 설정 항목은 [모델·API 설명](API-MODELS.md)을 참고합니다.

## 문제가 생기면

| 증상 | 확인과 다음 행동 |
|---|---|
| No module named | 04의 .venv 선택, 같은 Python으로 requirements 설치 |
| Could not import module app | app.py가 있는 04 폴더에서 서버를 실행했는지 확인 |
| 8000 포트 사용 중 | 기존 서버 Terminal을 찾아 사용하거나 Ctrl+C로 종료 |
| API에 연결하지 못함 | 서버 실행 여부, 브라우저 /health 확인 |
| 422 | 요청 필드 이름·길이·UUID·true/false 형식 확인 |
| 404 | 요청 주소와 실제 생성 ID 확인. 삭제·재시작 후 임시 메모는 없을 수 있음 |
| 400 | 기본 자료·프롬프트 파일 형식 확인 |
| 502 | 모델 ID·키·사용량·로컬 모델 상태 확인 |
| 503 | Supabase URL·서버용 키·테이블·권한 확인 |
| 답변은 왔는데 saved=false | save 선택 여부와 storage_error 확인. 저장만 실패했으면 같은 record로 재시도 |

SQL 실행 뒤 빈 테이블은 정상입니다. 예시 조회의 []도 조건에 맞는 선택한 상담이 아직 없다는 뜻입니다. 오류 문구가 나온 경우와 구분하세요. 질문할 때는 실행 파일·입력·오류를 적고 실제 키는 지웁니다.
