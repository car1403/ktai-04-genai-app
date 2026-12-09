# Part 02 · my-app 통합 복습

[Part 목차](README.md) · [내 프로젝트 안내](../my-app/README.md)

챕터별 실행과 코드 수정을 마친 뒤 진행합니다. 앞 Part에서 만든 my-app 파일을 유지하고 이번 기능을 추가합니다.

## 직접 작성할 것

대상 파일: `db.py`, `crud_demo.py`

환경변수로 연결하고 create_note·list_notes·get_note·update_note·delete_note 함수를 작성합니다. 임시 crud_demo.py에서 함수를 호출합니다.

챕터 파일을 import하지 말고 배운 함수·클래스를 자신의 파일에 작성합니다. import는 파일 맨 위에 모으고, 같은 이름의 함수나 같은 주소를 중복으로 남기지 않습니다.

## 합치는 순서

1. my-app에 db.py와 crud_demo.py를 만듭니다. [07단원](07-crud-functions/README.md)의 두 파일을 읽고 직접 작성합니다.
2. db.py에는 DBError·get_client와 다섯 CRUD 함수를 넣습니다. 함수 안에서는 input() 대신 인자를 받습니다.
3. crud_demo.py에서 함수들을 import하고 생성 → 조회 → 수정 → 삭제를 호출합니다.
4. 과정 최상위에서 새 Terminal을 열어 `cd my-app` 후 `..\.venv\Scripts\python.exe crud_demo.py`를 실행합니다. macOS는 `../.venv/bin/python crud_demo.py`입니다.
5. 이 데모는 마지막에 자신이 만든 메모를 삭제합니다. Table Editor에서 저장을 자세히 보고 싶으면 삭제 호출을 잠시 주석 처리하고, 확인 후 해당 ID만 정리합니다.

## 실행과 확인

my-app의 Python 프로그램으로 만든 메모가 Supabase Table Editor에 보이는지 확인합니다. app.py에는 아직 DB를 연결하지 않습니다.

[my-app 실행 안내](../my-app/README.md)에 따라 실행합니다. 챕터 서버는 먼저 종료합니다. .env는 과정 최상위의 설정을 그대로 사용합니다.

## 막혔을 때

먼저 이번 Part의 실행 코드를 다시 읽습니다. 통합 위치가 헷갈리면 [Part 02 종료 시점 참고](../reference/07-crud-functions/README.md)와 자신의 코드를 비교합니다. 참고 폴더를 내 서버 대신 실행할 필요는 없습니다.
