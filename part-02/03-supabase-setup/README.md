# Supabase 프로젝트와 테이블 준비 · 4시간

[파트 목차](../README.md) · [연결 랩](../labs/03-supabase-setup/README.md) · [환경 설치](../../SETUP.md)

## 무엇을 준비하나요?

Supabase는 PostgreSQL 데이터베이스를 웹 화면과 API로 사용할 수 있는 서비스입니다. 이 단원에서는 데이터를 넣을 공간과 Python의 연결 정보를 준비합니다. 다음 단원에서 메모를 생성·조회·수정·삭제하고, 이후 같은 기능을 FastAPI에 연결합니다.

준비물은 인터넷 브라우저, 로그인할 계정, 04 폴더를 연 VS Code입니다. Python 패키지는 [SETUP](../../SETUP.md)에서 설치합니다. 이 단원의 Python 파일은 Supabase에 직접 연결하므로 **FastAPI 서버를 켜지 않아도 됩니다.** 별도 PostgreSQL·Docker·pgvector 설치도 필요하지 않습니다.

| 지금 보는 위치 | 할 일 |
|---|---|
| 웹의 Supabase Dashboard | 프로젝트·테이블 생성, URL·키 확인 |
| 내 컴퓨터의 VS Code | .env 작성, 제공 Python 파일 실행 |

아래 순서대로 진행하고, 각 단계의 확인 결과를 보고 다음으로 넘어가세요.

| 이름 | 쉬운 뜻 | 수업에서 사용하는 것 |
|---|---|---|
| 프로젝트 | 하나의 DB 작업 공간 | 본인의 실습 프로젝트 |
| 테이블 | 같은 종류의 자료를 담는 표 | learning_notes |
| 행 | 저장된 자료 한 건 | 내가 작성한 메모 한 개 |
| 열 | 자료의 항목 | id·title·content·created_at |
| SQL Editor | DB에 명령을 실행하는 화면 | 제공 SQL로 테이블 생성 |
| Table Editor | 테이블과 행을 보는 화면 | Python이 저장한 메모 확인 |

## 1. 가입·로그인하고 개인 프로젝트 만들기

진행 순서는 **로그인 → 조직 선택 → 프로젝트 생성 → 테이블 생성 → URL·키 복사 → Python 연결 확인**입니다. 각자 본인의 계정과 프로젝트로 실습합니다.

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

## 2. 테이블 만들기

1. VS Code에서 [data/schema.sql](../../data/schema.sql)을 엽니다.
2. Supabase 프로젝트의 SQL Editor에서 New query를 선택합니다.
3. 파일 전체를 붙여 넣고 Run을 누릅니다.
4. 실행 오류가 없는지 확인한 뒤 Table Editor에서 public 스키마의 두 테이블을 찾습니다.

SQL은 DB에 보낼 명령문입니다. `public`은 테이블을 담는 기본 구역(스키마) 이름입니다. 이 수업의 테이블은 `public.learning_notes`, `public.ktai_chat_logs`입니다.

### SQL Editor에서 실제로 실행하기

1. VS Code에서 schema.sql 파일을 열고 파일 내용만 전체 선택해 복사합니다. 문서에서 코드 블록을 둘러싼 백틱 표시는 붙여 넣지 않습니다.
2. Supabase에서 프로젝트 이름을 확인하고 왼쪽 **SQL Editor**를 엽니다.
3. 새 쿼리를 만들고 복사한 내용을 붙여 넣습니다. 처음 실행할 때는 일부 줄만 선택하지 말고 파일 전체를 실행합니다.
4. **Run**을 누릅니다. 완료 안내가 나오고 빨간 오류가 없으면 다음으로 진행합니다. 테이블 생성은 데이터를 조회하는 명령이 아니므로 결과 행이 나오지 않아도 정상입니다.
5. **Table Editor**로 이동해 `public` 스키마를 확인합니다. 목록에 두 테이블이 없으면 화면을 새로고침합니다.

기존의 같은 이름 테이블을 화면에서 다시 만들지 않습니다. 파일에는 테이블 구조와 접근 권한 설정이 함께 있으므로 전체를 실행합니다.

| 테이블 | 먼저 배울 내용 |
|---|---|
| learning_notes | 제목·내용으로 Python과 FastAPI CRUD |
| ktai_chat_logs | 실제 질문·답변·상태·피드백 저장 |

learning_notes는 다음 구조입니다. 아래는 구조 설명이며 실제 실행에는 schema.sql 전체를 사용합니다.

```sql
create table if not exists public.learning_notes (
    id uuid primary key default gen_random_uuid(),
    title text not null check (length(trim(title)) between 1 and 100),
    content text not null check (length(trim(content)) between 1 and 2000),
    created_at timestamptz not null default now()
);
```

id는 DB가 UUID로 만들고 created_at은 DB가 시간을 채웁니다. Python에서는 title과 content만 보내면 됩니다. UUID는 긴 식별자이므로 생성 결과의 id를 복사하거나 변수에 담아 다음 작업에 사용합니다.

| 열 | 형식 | 누가 채우나요? |
|---|---|---|
| id | uuid · 긴 고유 식별자 | DB가 자동 생성. 1·2·3 자동 증가 번호가 아님 |
| title | text · 문자열 | Python에서 제목 입력. 공백 제외 1~100자 |
| content | text · 문자열 | Python에서 내용 입력. 공백 제외 1~2,000자 |
| created_at | timestamptz · 시간대가 있는 시각 | DB가 생성 시각 입력 |

상담용 ktai_chat_logs는 질문·답변·모델·상태·피드백을 저장합니다. 지금은 테이블만 준비하고 Part 04에서 실제 내용을 채웁니다. 이 테이블의 id는 Python이 UUID를 먼저 만들어 보내므로 SQL Editor에서 임의의 빈 행을 추가할 필요가 없습니다.

### 접근 권한 설정은 무엇인가요?

schema.sql의 `enable row level security`는 RLS(행 단위 접근 제어)를 켭니다. `revoke`는 브라우저용 역할의 직접 접근을 제한하고, `grant`는 서버 역할에 실습에 필요한 작업을 허용합니다.

이 수업은 서버용 Secret key로 Python에서 접근합니다. RLS를 끄거나 모든 사용자에게 접근을 허용하는 정책을 따로 추가하지 않아도 제공 코드로 실습할 수 있습니다. SQL Editor에서 데이터가 보이는 것과 Python API 연결 성공은 별도로 확인합니다.

## 3. 실제 생성 결과 확인

[check_setup.sql](../../data/check_setup.sql)의 확인 쿼리를 **블록별로 선택해 실행**합니다. SQL Editor에서 여러 명령을 한 번에 실행하면 마지막 결과만 보일 수 있습니다.

- 테이블 조회에는 learning_notes·ktai_chat_logs 두 행이 보입니다.
- 열 조회에서 learning_notes.id의 기본값에 gen_random_uuid()가 보입니다.
- 처음에는 행 개수가 0이어도 정상입니다. 테이블 준비와 실제 행 저장은 다른 단계입니다.

실행할 때는 check_setup.sql에서 **첫 번째 SELECT 문 전체를 세미콜론까지 선택 → Run → 결과 확인** 순서로 진행합니다. 두 번째·세 번째 SELECT도 각각 선택해서 실행합니다.

| 확인 블록 | 처음 설치한 뒤 예상 결과 |
|---|---|
| 테이블·RLS | learning_notes·ktai_chat_logs 두 행, rowsecurity는 true |
| 열·기본값 | learning_notes의 네 열, id의 기본값에 gen_random_uuid(), created_at에 now() |
| 행 개수 | 각 테이블의 count가 0. 이미 연습했다면 0보다 클 수 있음 |

Table Editor에서도 learning_notes를 열어 id·title·content·created_at 열이 있는지 봅니다. 행이 하나도 없는 빈 표가 보여도 정상입니다. 테이블이 생긴 것과 메모가 저장된 것은 다른 단계입니다.

이미 같은 이름의 테이블이 있어도 CREATE TABLE IF NOT EXISTS는 기존 열을 자동으로 변경하지 않습니다. 이전 실습과 구조가 다르면 열 조회 결과와 제공 SQL을 먼저 비교하세요.

## 4. URL과 서버용 키 설정

### 4-1. Project URL 복사하기

1. Supabase에서 방금 만든 프로젝트를 엽니다.
2. 프로젝트의 **Connect**를 누릅니다.
3. 앱 연결 안내에서 **Project URL**을 찾아 복사합니다. `https://…supabase.co` 형태의 주소입니다.
4. 복사한 값은 아래 `.env`의 `SUPABASE_URL`에 넣습니다.

Connect에는 DB에 직접 접속하는 연결 문자열도 나올 수 있습니다. `postgresql://…`로 시작하는 값이나 Dashboard의 브라우저 주소는 이 자리에 넣지 않습니다.

### 4-2. 서버용 Secret key 복사하기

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

### 4-3. VS Code의 .env에 입력하기

1. VS Code에서 `ktai-04-genai-app` 폴더를 엽니다.
2. `app.py`와 같은 위치의 `.env`를 엽니다. 없다면 [.env.example](../../.env.example)을 복사해 이름을 `.env`로 바꿉니다. `.env.txt`가 되지 않도록 확인합니다.
3. 기존 LLM 설정은 유지하고 아래 두 줄에 본인의 값을 입력합니다. 같은 이름의 설정이 이미 있으면 그 줄을 수정합니다.

```dotenv
SUPABASE_URL=https://본인프로젝트.supabase.co
SUPABASE_SERVICE_ROLE_KEY=sb_secret_본인의_전체_키
```

위 값은 형식을 보여 주는 예입니다. 그대로 실행하지 말고 본인이 복사한 값으로 바꿉니다. `.env.example`은 배포용 빈 양식으로 두고, 실제 값은 `.env`에만 저장합니다.

4. 파일을 저장합니다. FastAPI 서버가 실행 중이면 Terminal에서 Ctrl+C로 종료한 뒤 [서버 실행 명령](../../SETUP.md#3-서버-실행)으로 다시 시작합니다.

`SUPABASE_SERVICE_ROLE_KEY`는 [수업 코드](../../common/storage.py)가 읽는 변수명입니다. 새 Secret key를 넣어도 이 이름을 유지합니다. 프로젝트 URL과 키는 반드시 같은 프로젝트에서 복사합니다.

Python은 `.env.example`이 아니라 `.env`를 읽습니다. 저장 후 새로 Python 파일을 실행하면 새 설정을 읽습니다. FastAPI는 실행 중인 프로세스에 설정이 남을 수 있으므로 종료·재시작합니다. 키 값 앞뒤에 설명·줄바꿈·생략 기호를 붙이지 않습니다.

서버용 키는 DB에 대한 큰 권한이 있으므로 본인의 Python 실행 환경에서만 사용합니다. HTML·JavaScript·Git 저장소·채팅·실습 결과 캡처에 키를 넣지 않습니다. 제공 SQL은 RLS를 켜고 브라우저용 역할의 직접 접근을 제한합니다.

## 5. Python 연결 준비와 DB 요청 구분

[example.py](example.py)를 04 가상환경으로 ▶ 실행합니다. client 준비 완료 안내가 나오면 SDK 객체를 만든 것입니다. 이 안내만으로 DB 조회까지 성공했다고 판단하지 않습니다.

다음 단원의 [02-list-notes.py](../04-save-and-read/02-list-notes.py)를 실행해 DB 응답을 확인합니다. 처음 조회 결과가 []이면 테이블은 연결됐고 저장된 메모가 아직 없다는 뜻입니다. 서버를 켜 둔 상태에서 .env를 바꿨다면 서버도 종료·재시작합니다.

### 실제 행이 들어가는 것까지 확인하기

1. 먼저 목록 조회가 오류 없이 끝나는지 확인합니다.
2. [01-create-note.py](../04-save-and-read/01-create-note.py)를 실행합니다. 실행할 때마다 새 메모 한 건이 생깁니다.
3. Terminal 출력에서 생성된 id와 제목을 찾습니다.
4. Supabase의 Table Editor → public → learning_notes를 열고 새로고침합니다.
5. Terminal과 같은 id·title·content가 보이면 **Python → Supabase 저장**까지 성공한 것입니다. id와 created_at도 자동으로 채워졌는지 봅니다.

반복 실행으로 행이 여러 개 생겨도 오류가 아닙니다. 다음 단원에서 본인이 만든 ID로 조회·수정·삭제합니다.

### 막히는 지점 확인하기

| 증상 | 먼저 확인할 것 |
|---|---|
| New project를 찾기 어려움 | 로그인 완료 여부와 현재 선택한 조직 |
| 키가 없거나 복사할 수 없음 | 프로젝트의 Settings → API Keys에서 Secret key 생성 여부와 본인 권한 |
| URL·키 누락 안내 | 04 폴더의 `.env`인지, 저장했는지, 변수명이 정확한지 |
| Invalid API key·401·권한 오류 | 같은 프로젝트의 Secret key 전체를 복사했는지, Publishable key나 DB 비밀번호를 넣지 않았는지 |
| 테이블이 없다는 오류 | 같은 프로젝트에서 schema.sql 전체를 실행했는지 |
| SQL 실행 중 열·제약 조건 오류 | 기존 테이블의 실제 열과 제공 schema.sql을 비교. 기존 테이블은 자동 변경되지 않음 |
| SQL은 성공했는데 Python은 실패 | .env 위치, URL과 키의 프로젝트 일치 여부, 04 가상환경 선택 |
| Table Editor에 방금 저장한 행이 안 보임 | 화면 새로고침, 필터 해제, public 스키마와 같은 프로젝트 확인 |

질문할 때는 오류 문구만 공유하고 실제 키 값은 지웁니다.

## 완료 기준과 다음 단계

다음 네 가지를 직접 확인했으면 [Python CRUD](../04-save-and-read/README.md)로 진행합니다.

- 내 프로젝트에서 두 테이블과 열을 찾을 수 있습니다.
- URL·Secret key·DB 비밀번호의 차이를 설명할 수 있습니다.
- 04의 .env를 저장하고 Python 목록 조회가 성공했습니다.
- Python으로 생성한 메모와 같은 ID의 행을 Table Editor에서 찾았습니다.

이 프로젝트는 05에서도 사용하며, 05에서는 별도 RAG 테이블과 vector 확장을 추가합니다. 04의 두 테이블은 계속 보관합니다.

[공식 테이블 안내](https://supabase.com/docs/guides/database/tables) · [공식 API 키 안내](https://supabase.com/docs/guides/getting-started/api-keys)
