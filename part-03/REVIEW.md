# Part 03 · my-app 통합 복습

[Part 목차](README.md) · [내 프로젝트 안내](../my-app/README.md)

챕터별 실행과 코드 수정을 마친 뒤 진행합니다. 앞 Part에서 만든 my-app 파일을 유지하고 이번 기능을 추가합니다.

이번에 작성할 파일은 [my-app 안내](../my-app/README.md)에서 엽니다. 파일의 번호 주석 아래에 실제 코드를 작성하고, 아직 배우지 않은 영역은 다음 Part까지 주석으로 남겨 둡니다.

## 직접 작성할 것

대상 파일: `app.py, db.py`

기존 notes 딕셔너리와 /notes 함수들을 DB 함수 호출로 교체합니다. 입력 검증과 404·503 예외 처리도 추가합니다.

챕터 파일을 import하지 말고 배운 함수·클래스를 자신의 파일에 작성합니다. import는 파일 맨 위에 모으고, 같은 이름의 함수나 같은 주소를 중복으로 남기지 않습니다.

## 합치는 순서

1. my-app/app.py의 `notes = {}`와 기존 /notes 다섯 함수만 지웁니다. /item·/health와 입력 모델은 유지합니다.
2. 파일 맨 위에 `import db`를 추가하고 [08단원 app.py](08-db-api/app.py)의 /notes 함수들을 자신의 파일에 작성합니다.
3. [09단원 app.py](09-input-and-errors/app.py)를 보며 기존 NoteInput을 검증 기능이 있는 정의로 교체합니다. 필요한 import도 합칩니다.
4. missing_record·database_error 두 예외 처리 함수를 추가합니다. db.py는 Part 02에서 작성한 것을 사용합니다.
5. 내 서버의 /docs에서 CRUD·빈 값·없는 UUID를 실행합니다. 새 서버로 바뀌었는지는 /health로 먼저 확인합니다.

이번에 필요한 import는 다음과 같습니다. 기존 줄에 있는 이름은 중복해서 추가하지 않습니다. BaseModel·Field·UUID·FastAPI·HTTPException은 앞 Part의 것을 유지합니다.

```python
import db
from fastapi import Query
from fastapi.responses import JSONResponse
from pydantic import ConfigDict, field_validator
```

`@app.exception_handler`는 DB 함수에서 발생한 오류를 HTTP 응답으로 바꾸는 연결입니다. 두 함수를 app.py에 한 번씩만 작성합니다.

## 실행과 확인

Swagger에서 CRUD 후 서버를 재시작해도 데이터가 남는지 확인합니다. 같은 /notes 주소가 어떤 저장소를 사용하는지 설명합니다.

[my-app 실행 안내](../my-app/README.md)에 따라 실행합니다. 챕터 서버는 먼저 종료합니다. .env는 과정 최상위의 설정을 그대로 사용합니다.

## 막혔을 때

먼저 이번 Part의 실행 코드를 다시 읽습니다. 통합 위치가 헷갈리면 [Part 03 종료 시점 참고](../reference/09-input-and-errors/README.md)와 자신의 코드를 비교합니다. 참고 폴더를 내 서버 대신 실행할 필요는 없습니다.

## 내 코드 완료 조건

- [ ] Swagger의 /notes가 내 db.py를 호출함
- [ ] 서버 재시작 후에도 저장된 데이터가 남음
- [ ] 공백 입력 422와 삭제한 UUID 조회 404를 확인함

작성한 파일·함수와 실행한 입력·결과를 짧게 기록합니다. 전체 앱의 적용 과제는 [내 프로젝트로 바꾸는 응용](../my-app/PROJECT-PRACTICE.md)에서 이어갑니다.

## 복습을 마친 다음

[마지막 챕터 다시 보기](09-input-and-errors/README.md) · [다음 학습 단계](../part-04/README.md)
