# Part 05 · my-app 통합 복습

[Part 목차](README.md) · [내 프로젝트 안내](../my-app/README.md)

챕터별 실행과 코드 수정을 마친 뒤 진행합니다. 앞 Part에서 만든 my-app 파일을 유지하고 이번 기능을 추가합니다.

## 직접 작성할 것

대상 파일: `few_shot.py, app.py`

선택한 DB 기록을 가져오는 함수와 반복문으로 프롬프트를 만드는 함수를 작성합니다. QuestionInput에 few_shot 필드를 추가하고 /api/answer에서 연결합니다.

챕터 파일을 import하지 말고 배운 함수·클래스를 자신의 파일에 작성합니다. import는 파일 맨 위에 모으고, 같은 이름의 함수나 같은 주소를 중복으로 남기지 않습니다.

## 합치는 순서

1. my-app에 few_shot.py를 만들고 [14단원 코드](14-build-few-shot/few_shot.py)의 load_examples·format_examples·build_prompt를 직접 작성합니다.
2. app.py의 import에 `import few_shot`을 추가합니다. 기존 QuestionInput에 `few_shot: StrictBool = False`를 추가합니다.
3. [15단원 app.py](15-integrated-app/app.py)의 answer_question을 보며 기존 같은 함수 전체를 교체합니다. 먼저 예제를 조회하고, 프롬프트 구성 → 모델 호출 → 저장으로 이어지는 순서를 확인합니다.
4. /api/examples 함수도 추가합니다. 다른 메모·대화 API와 예외 처리 함수는 그대로 둡니다.
5. POST /api/answer에 `"few_shot": true`를 넣어 실행합니다. 같은 category로 선택한 예제가 있으면 used_count가 1 또는 2이고, 없으면 0입니다.
6. 웹은 선택입니다. [제공 HTML](15-integrated-app/web/index.html)을 my-app/web/index.html에 두고, app.py 상단에 Path·FileResponse import와 맨 아래에 page 함수를 추가합니다. http://127.0.0.1:8000 에서 엽니다.

## 실행과 확인

같은 category의 예제가 있을 때와 없을 때를 실행합니다. few_shot.used_count와 실제 입력 구성을 확인합니다. 원하면 web/index.html도 연결합니다.

[my-app 실행 안내](../my-app/README.md)에 따라 실행합니다. 챕터 서버는 먼저 종료합니다. .env는 과정 최상위의 설정을 그대로 사용합니다.

## 막혔을 때

먼저 이번 Part의 실행 코드를 다시 읽습니다. 통합 위치가 헷갈리면 [Part 05 종료 시점 참고](../reference/15-integrated-app/README.md)와 자신의 코드를 비교합니다. 참고 폴더를 내 서버 대신 실행할 필요는 없습니다.
