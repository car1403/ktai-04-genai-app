# Part별 통합 복습 프로젝트

[전체 목차](../README.md) · [환경 설정](../SETUP.md)

먼저 각 챕터 폴더의 코드를 실행하고 수정합니다. 그 다음 Part 마지막에 이 폴더에 직접 작성하며 복습합니다. app.py는 주석만 있는 시작 파일입니다.

| 복습 | 내 프로젝트에 추가할 내용 |
|---|---|
| [Part 01](../part-01/REVIEW.md) | 첫 서버, 단일 CRUD, 메모리 메모 CRUD |
| [Part 02](../part-02/REVIEW.md) | db.py의 연결과 CRUD 함수, Python 호출 프로그램 |
| [Part 03](../part-03/REVIEW.md) | 메모 API를 DB 함수에 연결, 입력·오류 처리 |
| [Part 04](../part-04/REVIEW.md) | llm.py, chat_store.py, 질문·저장·조회·예제 선택 API |
| [Part 05](../part-05/REVIEW.md) | few_shot.py와 질문 API 연결, 선택 웹 화면 |

## 서버 실행

과정 최상위에서 새 Terminal을 엽니다. app.py를 작성한 뒤 실행합니다. 챕터 서버는 먼저 Ctrl+C로 종료합니다.

```powershell
cd my-app
..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS는 `../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000`입니다. http://127.0.0.1:8000/docs 에서 확인합니다. 일반 Python 파일은 같은 위치에서 `..\.venv\Scripts\python.exe 파일명.py`로 실행합니다.

키와 .env는 과정 최상위에 둡니다. 챕터나 reference 폴더의 Python 모듈을 가져오지 말고 자신의 파일 안에서 연결합니다. 막히면 각 Part의 REVIEW.md에서 종료 시점 참고 코드를 봅니다.
