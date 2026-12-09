# Part 01 · my-app 통합 복습

[Part 목차](README.md) · [내 프로젝트 안내](../my-app/README.md)

챕터별 실행과 코드 수정을 마친 뒤 진행합니다. my-app/app.py의 주석 아래에서 시작합니다.

이번에 작성할 파일은 [my-app 안내](../my-app/README.md)에서 엽니다. 파일의 번호 주석 아래에 실제 코드를 작성하고, 아직 배우지 않은 영역은 다음 Part까지 주석으로 남겨 둡니다.

## 직접 작성할 것

대상 파일: `app.py`

빈 파일에서 FastAPI 객체와 /health를 만들고, 단일 자료 CRUD 다음 메모리 /notes CRUD를 작성합니다.

챕터 파일을 import하지 말고 배운 함수·클래스를 자신의 파일에 작성합니다. import는 파일 맨 위에 모으고, 같은 이름의 함수나 같은 주소를 중복으로 남기지 않습니다.

## 합치는 순서

1. [첫 서버](01-create-server/app.py)의 import, app 객체, health 함수를 my-app/app.py에 직접 작성하고 실행합니다.
2. [단일 CRUD](02-basic-crud/app.py)의 ItemInput·item과 네 함수를 추가합니다. /health는 중복해서 작성하지 않습니다.
3. [메모리 메모](03-memory-notes/app.py)의 NoteInput·notes와 /notes 다섯 함수를 추가합니다. UUID·uuid4·Field import도 맨 위에 합칩니다.
4. Swagger에서 /item과 /notes를 각각 실행합니다. 챕터에서 추가한 응용 기능도 원하면 옮겨 봅니다.

## 실행과 확인

POST → 목록 → 상세 → PUT → DELETE를 실행합니다. 서버 재시작 후 메모가 사라지는 이유를 설명합니다.

[my-app 실행 안내](../my-app/README.md)에 따라 실행합니다. 챕터 서버는 먼저 종료합니다. .env는 과정 최상위의 설정을 그대로 사용합니다.

## 막혔을 때

먼저 이번 Part의 실행 코드를 다시 읽습니다. 통합 위치가 헷갈리면 [Part 01 종료 시점 참고](../reference/03-memory-notes/README.md)와 자신의 코드를 비교합니다. 참고 폴더를 내 서버 대신 실행할 필요는 없습니다.

## 내 코드 완료 조건

- [ ] /health와 /item CRUD를 실행함
- [ ] 메모 생성 ID로 상세·수정·삭제를 실행함
- [ ] 서버 재시작 시 메모리 데이터가 사라지는 이유를 설명함

작성한 파일·함수와 실행한 입력·결과를 짧게 기록합니다. 전체 앱의 적용 과제는 [내 프로젝트로 바꾸는 응용](../my-app/PROJECT-PRACTICE.md)에서 이어갑니다.

## 다음: 첫 Render 배포

복습한 로컬 서버가 실행되면 [작은 서버 배포](03a-render-deploy/README.md)로 인터넷 주소에서 확인합니다. 자신의 메모 서버로 확장할 때는 [my-app 배포 안내](../my-app/RENDER-DEPLOY.md)를 사용합니다.

## 복습을 마친 다음

[마지막 챕터 다시 보기](03-memory-notes/README.md) · [다음 학습 단계](03a-render-deploy/README.md)
