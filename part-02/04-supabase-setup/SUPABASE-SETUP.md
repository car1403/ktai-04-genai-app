# Supabase 가입부터 실제 연결까지

[04단원으로 돌아가기](README.md) · [환경 준비](../../SETUP.md)

DB를 처음 쓰면 아래 순서대로 진행합니다. 이 수업은 Supabase 웹의 PostgreSQL을 사용하므로 별도 Docker DB를 설치하지 않습니다. FastAPI 서버 없이 Python으로 직접 연결합니다.

## 1. 가입·로그인하고 개인 프로젝트 만들기

진행 순서는 **로그인 → 조직 선택 → 프로젝트 생성 → URL·키 복사 → 테이블 생성 → Python 연결 확인**입니다. 각자 본인의 계정과 프로젝트로 실습합니다.

### 1-1. Supabase에 로그인하기

1. 브라우저에서 [Supabase Dashboard](https://supabase.com/dashboard)를 엽니다.
2. 계정이 있으면 로그인합니다. 처음이면 로그인 화면의 가입 링크로 계정을 만듭니다.
3. GitHub 로그인 또는 이메일 등 화면에서 제공하는 방식을 선택합니다. 이메일 확인이나 추가 인증이 나오면 안내에 따라 완료합니다.
4. 로그인 후 프로젝트 목록 또는 조직 생성 화면이 보이는지 확인합니다.

여기서 하는 로그인은 **개발자가 관리 화면에 들어가는 로그인**입니다. 우리가 만들 상담 앱에 사용자 로그인 기능을 추가하는 단계는 아닙니다.

### 1-2. 조직 선택하기

조직(Organization)은 프로젝트를 묶는 공간입니다. 회사 계정이 없어도 개인 실습용으로 만들 수 있습니다.

1. 처음 가입해 조직이 없다면 화면 안내에 따라 조직을 만듭니다. 이름은 `ktai-study`처럼 알아보기 쉽게 입력합니다.
2. 요금제 선택이 나오면 실습에서는 Free를 선택합니다. 이미 조직이 있다면 사용할 조직을 선택합니다.
3. 해당 조직에서 **New project**를 누릅니다.

### 1-3. 프로젝트 생성하기

| 입력 항목 | 입력 예 또는 선택 기준 |
|---|---|
| Organization | 방금 만든 조직 또는 본인의 실습 조직 |
| Project name | `ktai-04-practice` |
| Database password | 직접 정하거나 생성 기능으로 만든 비밀번호를 따로 보관 |
| Region | 제공되는 지역 중 수강 위치와 가까운 곳 |

1. 필수 항목을 채우고 프로젝트 생성 버튼을 누릅니다.
2. DB 준비가 끝날 때까지 기다립니다. 준비 중에는 SQL 실행과 연결이 바로 되지 않을 수 있습니다.
3. 프로젝트 화면이 열리면 상단의 프로젝트 이름을 확인합니다. 다음 단계도 같은 프로젝트 안에서 진행합니다.

**Database password는 아래 `.env`의 API 키 자리에 넣지 않습니다.** 이 수업의 Python SDK는 프로젝트 URL과 서버용 API 키로 연결합니다. 이후 SQL Editor와 Table Editor도 이 프로젝트 안에서 사용합니다.

## 2. URL과 서버용 키 설정

### 2-1. Project URL 복사하기

1. Supabase에서 방금 만든 프로젝트를 엽니다.
2. 프로젝트의 **Connect**를 누릅니다.
3. 앱 연결 안내에서 **Project URL**을 찾아 복사합니다. `https://…supabase.co` 형태의 주소입니다.
4. 복사한 값은 아래 `.env`의 `SUPABASE_URL`에 넣습니다.

Connect에는 DB에 직접 접속하는 연결 문자열도 나올 수 있습니다. `postgresql://…`로 시작하는 값이나 Dashboard의 브라우저 주소는 이 자리에 넣지 않습니다.

### 2-2. 서버용 Secret key 복사하기

1. 같은 프로젝트의 **Settings → API Keys**를 엽니다.
2. **Secret keys** 영역을 찾습니다. 키가 없다면 생성 기능으로 서버용 키를 만듭니다. 이름을 묻는 경우 `ktai-backend`처럼 입력합니다.
3. 키 값의 표시·복사 기능으로 **`sb_secret_`로 시작하는 전체 값**을 복사합니다. 키 이름이나 가려진 `••••` 문자를 복사하지 않습니다.
4. 아래 `.env`의 `SUPABASE_SERVICE_ROLE_KEY`에 넣습니다.

Connect에서 바로 보이는 Publishable key와 여기서 사용할 Secret key는 다릅니다. 메뉴 이름과 배치는 바뀔 수 있으므로 화면이 다르면 [공식 API 키 안내](https://supabase.com/docs/guides/getting-started/api-keys)를 확인하세요.

| 값 | 쓰임 | 이 수업의 입력 위치 |
|---|---|---|
| Project URL | 접속할 프로젝트 주소 | `SUPABASE_URL` |
| Secret key (`sb_secret_…`) | Python 백엔드의 DB 접근 | `SUPABASE_SERVICE_ROLE_KEY` |
| Publishable key (`sb_publishable_…`) | 브라우저 등 공개 클라이언트용 | 이 실습의 서버용 키 자리에 넣지 않음 |
| Database password | DB 직접 접속용 비밀번호 | 이번 SDK 연결에서는 입력하지 않음 |

이전에 발급한 legacy `service_role`도 활성 상태라면 사용할 수 있지만, 처음 준비하는 수강생은 **Secret key**를 사용합니다. `anon`은 서버용 키가 아닙니다.

### 2-3. VS Code의 .env에 입력하기

1. VS Code에서 `ktai-04-genai-app` 폴더를 엽니다.
2. `requirements.txt`와 같은 위치인 **과정 최상위**의 `.env`를 엽니다. 챕터의 app.py·db.py 옆에 따로 만들지 않습니다. 없다면 [.env.example](../../.env.example)을 복사해 이름을 `.env`로 바꿉니다. `.env.txt`가 되지 않도록 확인합니다.
3. 기존 LLM 설정은 유지하고 아래 두 줄에 본인의 값을 입력합니다. 같은 이름의 설정이 이미 있으면 그 줄을 수정합니다.

```dotenv
SUPABASE_URL=https://본인프로젝트.supabase.co
SUPABASE_SERVICE_ROLE_KEY=sb_secret_본인의_전체_키
```

위 값은 형식을 보여 주는 예입니다. 그대로 실행하지 말고 본인이 복사한 값으로 바꿉니다. `.env.example`은 배포용 빈 양식으로 두고, 실제 값은 `.env`에만 저장합니다.

4. 파일을 저장합니다. FastAPI 서버가 실행 중이면 Terminal에서 Ctrl+C로 종료한 뒤 [서버 실행 명령](../../SETUP.md#3-챕터-서버-실행)으로 다시 시작합니다.

`SUPABASE_SERVICE_ROLE_KEY`는 직접 작성할 db.py가 읽는 변수명입니다. [연결 참고 코드](db.py)와 비교할 수 있습니다. 새 Secret key를 넣어도 이 이름을 유지합니다. 프로젝트 URL과 키는 반드시 같은 프로젝트에서 복사합니다.

Python은 `.env.example`이 아니라 `.env`를 읽습니다. 저장 후 새로 Python 파일을 실행하면 새 설정을 읽습니다. FastAPI는 실행 중인 프로세스에 설정이 남을 수 있으므로 종료·재시작합니다. 키 값 앞뒤에 설명·줄바꿈·생략 기호를 붙이지 않습니다.

서버용 키는 DB에 대한 큰 권한이 있으므로 본인의 Python 실행 환경에서만 사용합니다. HTML·JavaScript·Git 저장소·채팅·실습 결과 캡처에 키를 넣지 않습니다. 제공 SQL은 RLS를 켜고 브라우저용 역할의 직접 접근을 제한합니다.

## 3. 제공 SQL로 메모 테이블 생성

SQL이 처음이면 [파일 복사 → SQL Editor → Run → 표 확인](../../DATABASE-SETUP.md#4-part-02-메모-테이블-만들기) 순서로 따라갑니다. 메뉴에서 할 일과 SQL 문장의 역할을 설명합니다.

1. 현재 챕터의 sql/01-learning-notes.sql 파일을 엽니다.
2. [SQL 파일](sql/01-learning-notes.sql)의 열·기본값을 읽습니다. 아래에서 Supabase에 실행합니다.
3. Supabase 프로젝트의 SQL Editor → 새 쿼리에서 파일 내용을 붙여 넣고 Run을 누릅니다.
4. Table Editor에서 public 스키마의 learning_notes를 엽니다.
5. id·title·content·created_at 네 열이 보이는지 확인합니다. 처음에는 빈 표가 정상입니다.

| 열 | 값 |
|---|---|
| id | DB가 UUID 자동 생성. 1·2·3 자동 증가 번호가 아님 |
| title·content | Python에서 입력할 제목·내용 |
| created_at | DB가 저장 시각 자동 입력 |

SQL Editor에서 다음 SELECT를 실행하면 열·기본값을 볼 수 있습니다.

```sql
select column_name, data_type, column_default
from information_schema.columns
where table_schema='public' and table_name='learning_notes'
order by ordinal_position;
```

id의 기본값에는 gen_random_uuid(), created_at에는 now()가 보입니다. 01-learning-notes.sql의 RLS와 grant는 서버용 키의 DB 작업을 준비하는 설정입니다. RLS를 끄거나 공개 접근 정책을 추가할 필요는 없습니다.

상담 테이블 ktai_chat_logs는 11단원에서 별도 SQL로 만듭니다. 이미 예전 수업의 테이블이 있으면 그대로 사용할 수 있습니다. CREATE TABLE IF NOT EXISTS는 기존 열을 바꾸지 않으므로 구조가 다르면 열을 먼저 비교합니다.

## 4. Python 연결 코드 실행과 수정

[04단원](README.md)의 db.py와 connect_demo.py를 열어 실행합니다. 그 뒤 SELECT 열을 바꾸며 실습합니다. get_client만 준비한 것과 execute()까지 성공한 것은 다릅니다.

1. 현재 챕터 폴더의 Terminal에서 connect_demo.py를 실행합니다.
2. 초기 결과 []는 메모가 아직 없다는 뜻입니다. 오류가 아니며 SELECT 요청이 성공한 것입니다.
3. 다음 단원의 폴더에서 crud_create.py를 실행하고 내용을 바꿉니다.
4. 출력된 실제 ID를 Table Editor에서 찾습니다. 같은 제목·내용이 보이면 Python 저장까지 성공입니다.

## 막혔을 때

| 증상 | 확인할 것 |
|---|---|
| URL·키 누락 | 04 최상위 .env 파일과 정확한 변수 이름 |
| Invalid API key | 같은 프로젝트의 Secret key 전체인지. DB 비밀번호·Publishable key가 아닌지 |
| 올바른 Secret key인데 연결 생성부터 실패 | 과정 최상위에서 requirements 설치를 다시 실행해 supabase 2.16 이상인지 확인 |
| 테이블 없음 | 프로젝트·public 스키마·SQL 전체 실행 여부 |
| SDK 모듈 없음 | 04의 .venv와 requirements 설치 |
| SQL은 성공했는데 Python 실패 | .env와 SDK 요청, 키 권한을 별도로 확인 |
| 생성한 행이 안 보임 | Table Editor 새로고침·필터·같은 프로젝트·같은 ID |

키와 .env 전체를 출력하거나 공유하지 않습니다. DB 요청 실패 시 원본 코드와 오류 위치를 확인하고 설정을 고칩니다.
