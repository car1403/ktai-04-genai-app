# Part별 통합 복습 프로젝트

[전체 목차](../README.md) · [환경 설정](../SETUP.md) · [DB·SQL 준비](../DATABASE-SETUP.md)

먼저 챕터의 작은 프로그램을 실행하고 수정합니다. 그다음 각 Part의 REVIEW.md를 따라 이 폴더에 직접 작성합니다. **현재 Python 파일은 주석으로 된 작성 틀이며, 완성된 프로그램이 아닙니다.** Part 01에서 app.py를 작성한 뒤부터 서버를 실행할 수 있습니다.

## 주석을 보며 작성하는 방법

1. 이번 Part의 REVIEW.md와 대상 파일을 나란히 엽니다.
2. 파일의 `[번호]` 주석에서 작성할 함수와 이유를 읽습니다.
3. 챕터 코드를 참고해 해당 주석 아래에 실제 코드를 입력합니다. 주석은 설명이므로 그대로 두어도 됩니다.
4. 한 기능씩 작성하고 실행합니다. 다음 Part의 import를 미리 넣지 않습니다.
5. 같은 이름의 함수나 클래스는 기존 정의를 교체합니다. 파일 끝에 같은 함수를 다시 붙이지 않습니다.

## 파일과 작성 시점

| 파일 | 작성 시점 | 담당하는 일 |
|---|---|---|
| [app.py](app.py) | Part 01 → 03 → 04 → 05 → 06 | 주소·입력·함수 연결. 메모리는 Part 03에서 DB로 교체 |
| [db.py](db.py) | Part 02 | Supabase 연결과 메모 CRUD |
| [crud_demo.py](crud_demo.py) | Part 02 | 내가 만든 DB 함수를 Python에서 호출 |
| [llm.py](llm.py) | Part 04 | 실제 모델에 요청하고 model·answer 반환 |
| [chat_store.py](chat_store.py) | Part 04 | 대화 저장·조회·예제 선택 |
| [few_shot.py](few_shot.py) | Part 05 | DB 예제 조회와 프롬프트 문자열 구성 |
| [sql 폴더](sql/README.md) | Part 02·04 | 메모·상담 테이블 생성 SQL 정리 |
| [requirements.txt](requirements.txt) · [.python-version](.python-version) | 배포할 때 | Render 패키지·Python 버전. [배포 순서](RENDER-DEPLOY.md) 참고 |

각 Part의 합치는 순서와 완성 참고 코드:

- [Part 01 복습](../part-01/REVIEW.md) · [주석이 있는 참고 코드](../reference/03-memory-notes/README.md)
- [Part 02 복습](../part-02/REVIEW.md) · [주석이 있는 참고 코드](../reference/07-crud-functions/README.md)
- [Part 03 복습](../part-03/REVIEW.md) · [주석이 있는 참고 코드](../reference/09-input-and-errors/README.md)
- [Part 04 복습](../part-04/REVIEW.md) · [주석이 있는 참고 코드](../reference/12-history-and-selection/README.md)
- [Part 05 복습](../part-05/REVIEW.md) · [주석이 있는 참고 코드](../reference/15-integrated-app/README.md)
- [Part 06 복습](../part-06/REVIEW.md) · [웹 연결 참고 코드](../reference/19-web-app/README.md)

## 파일들이 연결되는 흐름

```text
Swagger / 선택 웹 화면
  → app.py: 요청의 주소와 입력을 확인
    → db.py: 메모 CRUD
    → few_shot.py: 과거 예제를 조회하고 프롬프트 구성 (Part 05)
    → llm.py: 실제 모델 답변 받기 (Part 04)
    → chat_store.py: 대화 저장·조회·예제 선택 (Part 04)
```

한 요청이 항상 모든 파일을 거치는 것은 아닙니다. 메모 CRUD는 모델을 호출하지 않습니다. 대화 조회·예제 선택·같은 대화 저장 재시도도 새 모델 요청을 만들지 않습니다.

## 실행하기

챕터 서버를 Ctrl+C로 종료하고, 과정 최상위에서 새 Terminal을 엽니다. app.py의 Part 01 코드를 작성한 뒤 실행합니다.

Windows:

```powershell
cd my-app
..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd my-app
../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

http://127.0.0.1:8000/health → http://127.0.0.1:8000/docs 순서로 확인합니다. 키와 .env는 과정 최상위에 둡니다.

Part 02의 일반 프로그램은 my-app 폴더에서 `..\.venv\Scripts\python.exe crud_demo.py`로 실행합니다. macOS는 `../.venv/bin/python crud_demo.py`입니다. 아직 주석뿐인 파일은 실행해도 출력이 없습니다.

## 실행 후 무엇을 확인하나요?

| Part | 확인할 결과 |
|---|---|
| 01 | /health가 200, /item·/notes CRUD 실행. 재시작 시 메모리 데이터 사라짐 |
| 02 | CRUD 함수의 반환값과 생성된 ID. 데모 마지막에 해당 행 삭제 |
| 03 | 같은 /notes가 DB를 사용하고 재시작 후에도 저장 유지 |
| 04 | 실제 answer·saved·record.id, 목록 조회와 예제 선택 |
| 05 | few_shot.used_count가 0·1·2로 현재 선택 기록과 일치 |
| 06 | 메뉴로 이동하며 메모 CRUD·실제 질문·기록·예제 선택 사용 |

## 프로젝트로 바꿔 보기

기본 연결을 마치면 [통합 응용](PROJECT-PRACTICE.md)으로 화면과 서버를 함께 바꿉니다. 자신의 기능과 실행 기록을 남기고 [프로젝트 시작 안내](../PROJECT-GUIDE.md)로 넘어갑니다.

## 막혔을 때

- app 객체가 없다는 오류: app.py가 아직 주석뿐인지, app = FastAPI()를 작성했는지 확인합니다.
- db에 함수가 없다는 오류: db.py에 해당 함수를 작성하고 저장했는지 확인합니다.
- import 오류: 파일명과 필요한 import를 확인합니다. 주석의 이름을 적어 둔 것만으로 함수가 생기지는 않습니다.
- Swagger에 같은 주소가 두 번 나옴: 교체할 기존 함수가 남아 있는지 확인합니다.

본인의 파일끼리 import합니다. 챕터나 reference 폴더를 import하는 대신 작성 중인 기능의 코드를 비교합니다. 이미 작성한 내 코드는 다음 Part에서도 유지합니다.

## Render에서 실행하기

먼저 자신의 코드를 작성해 로컬에서 실행한 뒤 [my-app Render 안내](RENDER-DEPLOY.md)를 따릅니다. 배포용 requirements.txt와 .python-version도 준비했습니다. 주석 틀만 있는 상태는 배포 가능한 서버가 아닙니다.
