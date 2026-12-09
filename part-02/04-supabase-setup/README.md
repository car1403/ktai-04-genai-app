# Supabase 설정과 연결 코드 작성 · 2시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`db.py`에서 URL·키를 읽는 과정을 보고 `connect_demo.py`의 SELECT를 바꿉니다. SQL은 Supabase에서 실행합니다.

## 실행 파일

- [db.py](db.py)
- [connect_demo.py](connect_demo.py)
- [sql/01-learning-notes.sql](sql/01-learning-notes.sql)

## 준비

DB와 SQL이 처음이면 [DB·SQL 준비 안내](../../DATABASE-SETUP.md)의 1~5절을 순서대로 따라갑니다. SQL 파일을 열어 놓는 것과 DB에서 실행하는 것은 다릅니다.

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

Supabase는 [상세 설정](../../part-02/04-supabase-setup/SUPABASE-SETUP.md)을 완료합니다. learning_notes 테이블은 04단원에서 생성합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-02\04-supabase-setup
..\..\.venv\Scripts\python.exe connect_demo.py
```

macOS:

```bash
cd part-02/04-supabase-setup
../../.venv/bin/python connect_demo.py
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 이 챕터는 FastAPI 서버를 켜지 않습니다. Python 프로그램은 실행 후 종료됩니다.

오류 없이 `[]`가 나오면 빈 메모 테이블에 실제 SELECT 요청이 성공한 것입니다. 클라이언트 생성만 성공한 것과 구분합니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `load_dotenv()` | 상위의 .env를 읽습니다. |
| `get_client()` | URL과 서버 키로 Supabase 클라이언트를 만듭니다. |
| `select(...).execute()` | 실제로 DB에 조회 요청을 보냅니다. |

load_dotenv()는 상위 04 .env를 읽습니다. get_client는 연결 도구를 만들며, execute()에서 실제 DB 요청이 발생합니다. 키는 반환하거나 출력하지 않습니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

connect_demo.py의 조회 대상을 id,title 두 열로 바꿔 실행하세요. 키 값은 출력하지 않습니다.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../../part-01/03a-render-deploy/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../05-create-read/README.md)
