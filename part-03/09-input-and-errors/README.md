# 입력 검사와 없는 데이터 처리 작성 · 3시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`app.py`의 NoteInput과 예외 처리 함수에서 입력 검증·404·503 응답을 배웁니다.

## 실행 파일

- [app.py](app.py)
- [db.py](db.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

Supabase는 [상세 설정](../../part-02/04-supabase-setup/SUPABASE-SETUP.md)을 완료합니다. learning_notes 테이블은 04단원에서 생성합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-03\09-input-and-errors
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-03/09-input-and-errors
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 서버는 실행한 Terminal을 켜 두고 http://127.0.0.1:8000/docs 를 엽니다. 일반 Python 프로그램은 실행 후 종료됩니다.

정상 CRUD 다음에 빈 제목·공백 제목·잘못된 UUID를 입력합니다. 422가 나오는지 확인하고, 삭제한 UUID를 다시 조회하면 404인지 확인합니다. DB 연결 실패는 503으로 처리합니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `Field·field_validator` | 길이를 검사하고 앞뒤 공백을 정리합니다. |
| `missing_record` | 없는 메모를 404로 응답합니다. |
| `database_error` | DB 요청 실패를 503으로 응답합니다. |

Field는 길이, field_validator는 공백 정리, ConfigDict는 추가 필드를 검사합니다. LookupError는 404, DBError는 503으로 변환합니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

메모 제목의 최대 길이를 30자로 바꾸고 안내 문구도 직접 작성하세요. 정상·빈 값·길이 초과를 각각 실행하세요.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../08-db-api/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../REVIEW.md)
