# Python으로 생성·조회 프로그램 작성 · 2시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`crud_create.py`와 `crud_read.py`에서 SDK의 insert·select를 직접 수정합니다.

## 실행 파일

- [db.py](db.py)
- [crud_create.py](crud_create.py)
- [crud_read.py](crud_read.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

Supabase는 [상세 설정](../../part-02/04-supabase-setup/SUPABASE-SETUP.md)을 완료합니다. learning_notes 테이블은 04단원에서 생성합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-02\05-create-read
..\..\.venv\Scripts\python.exe crud_create.py
..\..\.venv\Scripts\python.exe crud_read.py
```

macOS:

```bash
cd part-02/05-create-read
../../.venv/bin/python crud_create.py
../../.venv/bin/python crud_read.py
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 이 챕터는 FastAPI 서버를 켜지 않습니다. Python 프로그램은 실행 후 종료됩니다.

등록 결과의 id를 복사한 뒤 조회 프로그램의 입력에 붙입니다. Table Editor에서 같은 행을 찾습니다. ID는 실행할 때마다 달라집니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `crud_create.py의 insert` | 제목·내용을 딕셔너리로 보냅니다. |
| `result.data` | 응답 행 목록에서 생성된 ID를 찾습니다. |
| `crud_read.py의 select·eq` | 목록을 조회한 뒤 입력한 ID 한 건을 찾습니다. |

insert는 저장할 딕셔너리를 받고 select는 열을 고릅니다. result.data는 행 목록이며 [0]["id"]는 생성한 첫 행의 ID입니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

목록 조회에서 title·created_at만 가져오도록 바꾸고, 조회 개수를 3으로 제한하세요.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../04-supabase-setup/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../06-update-delete/README.md)
