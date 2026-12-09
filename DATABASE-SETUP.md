# DB와 SQL을 처음 사용하는 분을 위한 준비

[전체 목차](README.md) · [Supabase 로그인·URL·키](part-02/04-supabase-setup/SUPABASE-SETUP.md) · [Python 환경 설치](SETUP.md)

이 문서는 DB 설치와 SQL을 해 본 적이 없는 상태에서 따라가는 안내입니다. **Part 02에서 메모 테이블을 만들고, Part 04에서 상담 테이블을 추가**합니다. 한 번에 두 테이블을 만들 필요는 없습니다.

## 1. 무엇을 어디에 준비하나요?

데이터베이스(DB)는 프로그램을 껐다 켜도 메모와 대화를 보관하는 저장소입니다. 이 과정에서는 Supabase가 인터넷에 준비해 주는 PostgreSQL DB를 사용합니다. Supabase 프로젝트를 생성하면 DB도 함께 준비됩니다. 04 실습에서는 PC에 PostgreSQL이나 Docker를 설치하지 않습니다.

| 준비할 것 | 작업하는 곳 | 하는 일 |
|---|---|---|
| Supabase 프로젝트 | 브라우저 | 내 DB를 준비 |
| 메모·상담 테이블 | 브라우저의 SQL Editor | 데이터를 담을 표를 생성 |
| Python 패키지 | VS Code Terminal | Python에서 DB에 연결할 도구 설치 |
| URL·서버 키 | VS Code의 과정 최상위 .env | 내 프로젝트의 연결 정보 설정 |
| CRUD 프로그램 | 챕터의 Python 파일 | DB에 데이터 등록·조회·수정·삭제 |

SQL은 DB에 작업을 요청하는 문장입니다. `.sql` 파일은 그 문장을 담은 텍스트 파일입니다. **파일을 열거나 저장하는 것만으로 DB에 적용되지 않습니다. SQL Editor에서 실행해야 합니다.** Uvicorn이나 Python으로 .sql 파일을 실행하지 않습니다.

## 2. 먼저 알아둘 용어

| 용어 | 메모 실습에서의 의미 |
|---|---|
| 프로젝트 | 내 DB와 연결 설정이 들어 있는 Supabase 작업 공간 |
| 테이블 | 메모를 모아 두는 표. 이름은 learning_notes |
| 열(column) | id·title·content처럼 값의 종류 |
| 행(row) | 메모 한 건. 메모 두 개를 저장하면 두 행 |
| public | 수업에서 테이블을 만드는 기본 스키마. 표를 묶는 공간의 이름 |
| id / 기본 키 | 메모 한 건을 구별하는 중복 없는 값 |
| UUID | `xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx` 모양의 긴 ID |
| null | 아직 값을 정하지 않은 상태. 숫자 0이나 빈 문자열과 다름 |

예를 들어 제목이 ‘첫 메모’, 내용이 ‘DB 연결 연습’이면 한 행에 title과 content가 저장됩니다. id는 어떤 메모를 수정하거나 삭제할지 찾을 때 사용합니다.

## 3. 프로젝트와 Python 환경 준비

1. [Supabase 상세 설정](part-02/04-supabase-setup/SUPABASE-SETUP.md)의 1절에 따라 가입·로그인합니다.
2. 실습용 조직에서 새 프로젝트를 만들고 DB 준비가 끝날 때까지 기다립니다.
3. 같은 안내의 2절에 따라 Project URL과 서버용 Secret key를 복사합니다.
4. VS Code에서 ktai-04-genai-app 폴더를 열고 .env.example을 .env로 복사합니다. requirements.txt와 같은 위치입니다.
5. .env에 SUPABASE_URL과 SUPABASE_SERVICE_ROLE_KEY를 입력하고 저장합니다. 키는 Python에서만 사용합니다.
6. [SETUP.md](SETUP.md)의 명령으로 .venv와 requirements를 설치합니다. Supabase SDK는 2.16 이상을 사용합니다.

이제 **브라우저는 내 Supabase 프로젝트**, **VS Code는 04 과정 폴더**를 열어 둡니다. 아래 SQL과 Python은 모두 같은 Supabase 프로젝트에 연결해야 합니다.

## 4. Part 02: 메모 테이블 만들기

### 4-1. SQL 파일 열고 복사하기

1. VS Code 왼쪽 탐색기에서 part-02 → 04-supabase-setup → sql을 펼칩니다.
2. [01-learning-notes.sql](part-02/04-supabase-setup/sql/01-learning-notes.sql)을 클릭합니다.
3. 파일 내용 영역을 클릭합니다.
4. Windows는 Ctrl+A → Ctrl+C, macOS는 Command+A → Command+C로 파일 내용을 모두 복사합니다.

Markdown 문서에서 복사한다면 아래 코드 내용만 복사합니다. 코드 블록의 시작·끝 표시는 SQL에 포함하지 않습니다.

```sql
-- 수강생 개인 Supabase 프로젝트의 SQL Editor에서 한 번 실행합니다.
create table if not exists public.learning_notes (
    id uuid primary key default gen_random_uuid(),
    title text not null check (length(trim(title)) between 1 and 100),
    content text not null check (length(trim(content)) between 1 and 2000),
    created_at timestamptz not null default now()
);
alter table public.learning_notes enable row level security;
revoke all on public.learning_notes from anon, authenticated;
grant select, insert, update, delete on public.learning_notes to service_role;
```

### 4-2. SQL Editor에 붙여 넣고 Run 누르기

1. 브라우저에서 **본인 프로젝트**를 엽니다. 상단 프로젝트 이름을 확인합니다.
2. 왼쪽 메뉴의 **SQL Editor**를 누릅니다.
3. 새 쿼리 탭을 만듭니다. 화면에 따라 New query 또는 + 버튼으로 표시될 수 있습니다.
4. 쿼리 이름을 지정할 수 있으면 `01 메모 테이블 생성`처럼 입력합니다.
5. 큰 SQL 입력 영역에 복사한 내용을 붙여 넣습니다. Python 코드나 실행 명령은 넣지 않습니다.
6. 첫 줄의 create table부터 마지막 grant 문까지 모두 들어갔는지 확인합니다. 마지막 문장은 세미콜론(;)으로 끝납니다.
7. 일부 문자만 선택된 상태라면 빈 곳을 클릭해 선택을 해제한 뒤 **Run**을 누릅니다. 일부만 선택하면 그 부분만 실행될 수 있습니다.
8. 아래 Results 또는 결과 영역을 확인합니다.

성공 안내나 `Success. No rows returned` 같은 문구가 나오면 테이블 생성 문장이 실행된 것입니다. **테이블 생성 작업은 데이터를 조회하는 작업이 아니므로 반환할 행이 없는 것**입니다.

빨간 오류가 나오면 다음 단계로 넘어가지 말고 맨 아래 오류를 확인합니다. 기존 쿼리 전체를 지우거나 테이블을 삭제하기 전에 아래 ‘막혔을 때’를 봅니다.

### 4-3. Table Editor에서 실제 표 확인하기

1. 왼쪽 메뉴에서 **Table Editor**를 누릅니다.
2. 스키마 선택이 있으면 public을 고릅니다.
3. 테이블 목록에서 learning_notes를 클릭합니다. 바로 보이지 않으면 목록을 새로고침합니다.
4. id·title·content·created_at 네 열이 있는지 확인합니다.
5. 처음에는 데이터 행이 없는 빈 표가 정상입니다. 아직 메모를 저장하지 않았습니다.

| 열 | 어떤 값인가요? | 누가 넣나요? |
|---|---|---|
| id | 메모를 구별하는 UUID | DB가 자동 생성 |
| title | 1~100자의 제목 | Python 프로그램에서 입력 |
| content | 1~2000자의 내용 | Python 프로그램에서 입력 |
| created_at | 생성 시각 | DB가 자동 입력 |

id는 1·2·3으로 증가하는 번호가 아닙니다. 메모를 저장할 때 Python이 id를 보내지 않아도 SQL의 default gen_random_uuid() 설정으로 DB가 만듭니다.

### 4-4. SQL이 하는 일 읽기

처음에는 SQL 전체를 외울 필요 없이 아래 역할을 짚어 봅니다.

| SQL 표현 | 의미 |
|---|---|
| create table | 새 표 만들기 |
| if not exists | 같은 이름의 표가 없을 때 만들기 |
| public.learning_notes | public 공간의 learning_notes 표 |
| text / uuid / timestamptz | 글자 / UUID / 시간 자료형 |
| primary key | 이 열을 각 행의 구별값으로 사용 |
| not null | 값이 빠진 행은 저장하지 않음 |
| default | 값을 보내지 않았을 때 자동으로 넣을 값 |
| check | 제목·내용이 허용 길이인지 검사 |
| alter table ... enable row level security | 테이블의 행 접근 제어를 켬 |
| revoke / grant | 공개 클라이언트 접근을 제한하고 서버 역할의 작업 권한을 지정 |

마지막 권한 문장까지 제공 파일 전체를 실행합니다. RLS를 끄거나 공개 정책을 따로 만들지 않습니다. Python은 서버용 키로 접근합니다.

## 5. 첫 데이터 넣고 확인하기

### 5-1. 먼저 Python 연결만 확인

1. [04단원 실행 안내](part-02/04-supabase-setup/README.md)를 따라 connect_demo.py를 실행합니다.
2. []가 나오면 조회는 성공했지만 아직 데이터가 없는 것입니다.
3. 오류가 나면 .env·프로젝트·테이블·패키지를 확인합니다. 프로그램이 끝나는 것은 정상이며 서버처럼 켜 두는 파일이 아닙니다.

### 5-2. Python으로 첫 행 등록

1. [05단원](part-02/05-create-read/README.md)으로 이동해 crud_create.py를 엽니다.
2. record의 title·content를 본인의 연습 문장으로 바꿉니다. 아직 id는 직접 넣지 않습니다.
3. 단원 안내 명령으로 프로그램을 실행합니다.
4. 출력의 id를 복사해 둡니다. **직접 실행해서 나온 실제 ID**를 사용합니다.
5. 브라우저의 Table Editor → learning_notes를 새로고침합니다.
6. 같은 제목·내용·ID의 한 행이 보이면 Python에서 DB 저장까지 성공한 것입니다.
7. crud_read.py를 실행하고 ID를 물으면 복사한 값을 붙여 넣고 Enter를 누릅니다.

Table Editor를 새로고침해도 행이 없으면 다른 프로젝트를 열었는지, 필터가 걸려 있는지, Python 출력에 오류가 있었는지 확인합니다.

### 5-3. SQL로 같은 데이터 조회하기

SQL Editor에 새 쿼리를 만들어 아래 문장만 붙여 넣고 Run을 누릅니다.

```sql
select id, title, content, created_at
from public.learning_notes
order by created_at desc
limit 5;
```

select는 읽기, from은 읽을 표, order by ... desc는 최근순, limit 5는 최대 다섯 행입니다. 저장된 메모가 한 건이면 한 행만 나옵니다. 이 조회는 저장된 데이터를 바꾸지 않습니다.

수정과 삭제는 [06단원](part-02/06-update-delete/README.md)의 작은 Python 프로그램으로 이어갑니다. 삭제할 때는 본인이 만든 메모의 ID를 지정합니다.

## 6. Part 04: 상담 테이블 추가하기

여기부터는 Part 04의 11단원에서 진행합니다. 앞에서 만든 learning_notes와 같은 프로젝트를 사용합니다.

1. VS Code에서 part-04 → 11-answer-and-save → sql → [02-chat-logs.sql](part-04/11-answer-and-save/sql/02-chat-logs.sql)을 엽니다.
2. 파일 내용 전체를 선택해 복사합니다.
3. 같은 Supabase 프로젝트의 SQL Editor에서 **새 쿼리**를 만듭니다. 이름은 `02 상담 테이블 생성`처럼 정합니다.
4. 내용을 붙여 넣고 선택 영역을 해제한 뒤 Run을 누릅니다.
5. 성공 안내 후 Table Editor → public → ktai_chat_logs를 엽니다.

사용할 SQL의 전체 내용입니다.

```sql
create table if not exists public.ktai_chat_logs (
    id uuid primary key,
    question text not null,
    category text not null check (category in ('요금', '배송', '계정')),
    provider text not null,
    model text,
    evidence text not null default '',
    answer text,
    status text not null check (status in ('answered', 'error', 'sample')),
    error_message text,
    elapsed_seconds double precision check (elapsed_seconds >= 0),
    helpful boolean,
    created_at timestamptz not null default now(),
    constraint valid_result check (
        (status = 'answered' and answer is not null and length(trim(answer)) > 0)
        or (status = 'error' and answer is null and error_message is not null)
        or status = 'sample'
    )
);
alter table public.ktai_chat_logs enable row level security;
revoke all on public.ktai_chat_logs from anon, authenticated;
grant select, insert, update on public.ktai_chat_logs to service_role;
```

### 6-1. 메모 테이블과 다른 점

| 열 | 저장할 값 |
|---|---|
| id | Python의 uuid4()로 만든 상담 UUID |
| question·answer | 실제 질문과 모델 답변 |
| evidence | 이번 질문에 함께 제공한 자료 |
| category | 요금·배송·계정 중 문의 유형 |
| provider·model | 제공사와 사용한 모델 |
| status | 이번 코드에서는 answered |
| helpful | 예제로 선택하면 true, 해제하면 false, 아직 선택 전이면 null |
| created_at | Python이 만든 UTC 시각 |

**상담 id에는 DB 자동 생성 기본값이 없습니다.** Python의 make_record가 만든 id를 함께 저장합니다. 메모 id는 DB가 만들고, 상담 id는 Python이 만든다는 차이가 있습니다.

SQL에 있는 error_message·elapsed_seconds와 error·sample 상태는 기존 테이블과의 호환용입니다. 이번 수업의 정상 대화 프로그램은 answered 기록만 저장합니다. helpful은 예제로 사용할지 선택하는 값입니다.

### 6-2. 실제 대화 한 건 저장

1. [11단원](part-04/11-answer-and-save/README.md)의 app.py 서버를 실행합니다.
2. http://127.0.0.1:8000/docs 를 열고 POST /api/answer를 펼칩니다.
3. Try it out을 누르고 단원의 JSON 예시를 넣습니다. provider는 자신의 연결로 맞추고 save를 true로 둡니다.
4. Execute를 누릅니다. 실제 모델 답변을 받은 뒤 응답에서 saved=true와 record.id를 확인합니다.
5. Table Editor → ktai_chat_logs를 새로고침합니다. 같은 ID의 질문·답변이 보이는지 확인합니다.
6. [12단원](part-04/12-history-and-selection/README.md)에서 기록 조회와 예제 선택을 진행합니다.

예제 선택과 Part 05 연결은 [13단원 데이터 준비](part-05/13-load-examples/README.md#예제-데이터-준비)를 따릅니다. 기존 대화에 helpful=true를 저장하면 같은 유형의 Few-shot 예제로 조회됩니다.

## 7. 다시 실행할 때 알아둘 점

테이블 생성 SQL은 보통 프로젝트마다 한 번 실행합니다. CREATE TABLE IF NOT EXISTS 때문에 같은 표가 있으면 새로 만들지 않지만, 기존 표의 열을 변경해 주지도 않습니다.

이미 실습한 프로젝트에서 열이 다르다면 Table Editor의 열 이름과 제공 SQL을 먼저 비교합니다. 테이블을 삭제해서 해결하지 않습니다. Python을 재실행하면 데이터 등록은 새 행을 만들 수 있으므로, 등록과 단순 조회를 구분합니다.

data/schema.sql은 두 테이블을 모아 둔 비교용 파일입니다. 처음 실습에서는 **04단원 SQL → 11단원 SQL** 순서로 사용하면 됩니다.

## 8. 막혔을 때

| 보이는 현상 | 확인할 순서 |
|---|---|
| SQL Editor 메뉴가 안 보임 | 조직 목록이 아닌 실제 프로젝트 화면인지 확인 |
| syntax error | SQL 전체를 복사했는지, 문장 중간이나 Markdown 코드 블록 표시가 포함됐는지 확인 |
| relation ... does not exist | 같은 프로젝트의 public에 해당 테이블 생성 SQL을 실행했는지 확인 |
| 성공인데 표가 안 보임 | Table Editor 새로고침 → public 선택 → 프로젝트 이름 확인 |
| 테이블은 있지만 행이 없음 | 테이블 생성과 데이터 등록은 별도. 등록 프로그램을 실행했는지 확인 |
| column ... does not exist | 이전 테이블의 열과 제공 SQL 비교. IF NOT EXISTS는 기존 열을 바꾸지 않음 |
| violates check / not-null constraint | 제목·내용·필수 값이 SQL의 조건과 맞는지 확인 |
| Invalid API key | Secret key 전체와 같은 프로젝트 URL인지, SDK가 2.16 이상인지 확인 |
| permission denied | SQL 마지막 revoke·grant까지 실행했는지, 서버용 키를 넣었는지 확인 |
| 저장은 실패했지만 답변은 있음 | 응답의 storage_error를 확인. 모델을 다시 호출하기 전에 DB 설정을 수정 |

도움이 필요하면 현재 프로젝트 이름, 실행한 파일명, 오류 문구를 확인합니다. 키와 .env 전체는 공유하지 않습니다.

공식 안내: [테이블](https://supabase.com/docs/guides/database/tables), [DB 개요](https://supabase.com/docs/guides/database/overview), [API 키](https://supabase.com/docs/guides/getting-started/api-keys).
