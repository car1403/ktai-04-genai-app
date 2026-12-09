# 작성한 CRUD를 함수로 정리 · 2시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`crud_demo.py`가 `db.py`의 CRUD 함수를 어떤 인자로 호출하는지 따라가고 함수를 수정합니다.

## 실행 파일

- [db.py](db.py)
- [crud_demo.py](crud_demo.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

Supabase는 [상세 설정](../../part-02/04-supabase-setup/SUPABASE-SETUP.md)을 완료합니다. learning_notes 테이블은 04단원에서 생성합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-02\07-crud-functions
..\..\.venv\Scripts\python.exe crud_demo.py
```

macOS:

```bash
cd part-02/07-crud-functions
../../.venv/bin/python crud_demo.py
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 이 챕터는 FastAPI 서버를 켜지 않습니다. Python 프로그램은 실행 후 종료됩니다.

생성 → 목록 → 상세 → 수정 → 삭제 순서로 출력됩니다. 이 프로그램은 자신이 만든 행을 마지막에 삭제합니다. 각 호출의 인자와 반환값을 따라갑니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `crud_demo.py` | 함수 호출 순서를 읽습니다. |
| `db.py의 CRUD 함수` | 인자로 받은 값을 SDK 요청에 넣고 결과를 return합니다. |
| `반환된 id` | 다음 조회·수정·삭제 호출의 인자로 씁니다. |

함수 인자로 title·content·ID를 받습니다. 반환값은 다음 작업에 사용합니다. 같은 함수는 곧 FastAPI에서도 호출하므로 함수 안에 input을 넣지 않습니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

db.py에 list_titles() 함수를 새로 만들고 제목만 조회해 반환하세요. crud_demo.py에서 호출하세요.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../06-update-delete/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../REVIEW.md)
