# Python으로 수정·삭제 프로그램 작성 · 2시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`crud_update.py`와 `crud_delete.py`에서 같은 ID를 수정·삭제합니다.

## 실행 파일

- [db.py](db.py)
- [crud_update.py](crud_update.py)
- [crud_delete.py](crud_delete.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

Supabase는 [상세 설정](../../part-02/04-supabase-setup/SUPABASE-SETUP.md)을 완료합니다. learning_notes 테이블은 04단원에서 생성합니다.

수정·삭제할 행이 없으면 [05단원](../05-create-read/README.md)의 등록 프로그램으로 먼저 만듭니다. Python 파일은 각자 독립적이지만 DB 데이터는 같은 프로젝트를 사용합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-02\06-update-delete
..\..\.venv\Scripts\python.exe crud_update.py
..\..\.venv\Scripts\python.exe crud_delete.py
```

macOS:

```bash
cd part-02/06-update-delete
../../.venv/bin/python crud_update.py
../../.venv/bin/python crud_delete.py
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 이 챕터는 FastAPI 서버를 켜지 않습니다. Python 프로그램은 실행 후 종료됩니다.

프로그램이 ID를 물으면 05단원에서 만든 실제 ID를 입력합니다. 먼저 수정 후 Table Editor에서 확인하고, 삭제 프로그램은 본인이 만든 행만 대상으로 실행합니다. 삭제 후 조회 결과는 `[]`입니다.

## 코드 이해하기

수정·삭제 결과가 []이면 입력한 ID와 일치하는 행이 없다는 뜻입니다. 잘못된 형식의 ID는 DB 오류가 날 수 있습니다. 05단원에서 출력된 실제 UUID를 그대로 복사하고, 삭제한 ID로 수정을 시도하지 않습니다.

| 읽을 위치 | 역할 |
|---|---|
| `input` | 작업할 ID를 입력받습니다. |
| `eq("id", note_id)` | 해당 ID 한 건만 대상으로 지정합니다. |
| `update·delete` | 내용 변경 또는 삭제를 실행합니다. 조건을 지우지 않습니다. |

eq("id", note_id)는 작업할 행을 한 건으로 제한합니다. update는 바꿀 열을 받고 delete는 일치하는 행을 삭제합니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

crud_update.py에서 새 제목과 내용도 input으로 받아 해당 ID만 수정하도록 바꾸세요.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../05-create-read/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../07-crud-functions/README.md)
