# Part 06 · my-app 화면 통합 복습

[Part 목차](README.md) · [my-app 안내](../my-app/README.md) · [완성 참고](../reference/19-web-app/README.md)

Part 05까지 직접 작성한 API를 유지하고 화면 이동·메모 CRUD·LLM 질문·기록·예제 선택 화면을 연결합니다. DB·LLM 함수를 다시 만들 필요는 없습니다.

## 작성 순서

1. my-app 안에 web 폴더를 만듭니다. [19단원 web](19-history-and-few-shot/README.md)의 index.html·memo.html·chat.html·history.html과 CSS·JS 파일들을 읽고 같은 이름으로 정리합니다. HTML은 화면 틀을 사용하고 메뉴 글자와 입력·결과 영역은 직접 수정합니다.
2. [웹 기초 설명](WEB-BASICS.md)의 Path·FileResponse·StaticFiles import를 app.py 맨 위에 추가합니다. 이미 있는 import는 중복 작성하지 않습니다.
3. app 객체를 만든 뒤 WEB 변수와 app.mount를 한 번 작성합니다. web 폴더를 먼저 준비해야 서버가 시작됩니다.
4. [19단원 app.py](19-history-and-few-shot/app.py) 끝의 home·memo_page·chat_page·history_page 네 함수를 app.py에 작성합니다. 이미 GET /에 연결된 page 함수가 있다면 그 함수 전체를 새 home 함수로 교체합니다.
5. 기존 /notes는 JSON API로 유지하고 메모 화면은 /memo에 연결합니다. /chat과 /history도 같은 이름의 화면 주소를 중복해서 만들지 않습니다.
6. 서버를 실행하고 / → /memo → /chat → /history → / 순서로 이동합니다. HTML 파일을 직접 열지 않습니다.

## 연결하면서 남길 주석

- HTML: 이 버튼과 결과 영역의 id가 무엇인지
- JS: 어떤 메서드·주소·입력값으로 요청하는지
- Python: 이 주소가 HTML인지 JSON인지, 기존 어떤 함수를 사용하는지

## 직접 수정한 기능 반영

16~19단원의 PRACTICE에서 만든 기능을 자신의 my-app에 반영합니다. 이어 [통합 응용](../my-app/PROJECT-PRACTICE.md)에서 화면 표시와 서버 입력·응답을 함께 수정합니다. 제공된 화면을 연결한 결과와 자신이 추가한 기능을 기록합니다.

## 확인할 결과

1. 화면에서 메모를 등록·수정·삭제할 수 있습니다.
2. 제공사를 맞추고 실제 모델에 질문해 답변과 저장 상태를 봅니다.
3. 기록 화면에서 같은 상담 ID를 찾고 예제로 선택합니다.
4. 질문 화면에서 같은 유형과 Few-shot을 골라 사용 예제 수를 확인합니다.
5. 질문 실패 시 버튼이 다시 활성화되고, 저장만 실패했을 때 답변이 유지되는지 코드에서 확인합니다.

서버 실행은 [my-app 안내](../my-app/README.md)를 사용합니다. 완성 참고를 import하지 않고 자신의 파일을 수정합니다.

## 내 코드 완료 조건

- [ ] 메뉴로 이동하며 CRUD·질문·기록·예제 선택을 실행함
- [ ] PRACTICE의 화면 수정 기능을 하나 이상 자신의 앱에 반영함
- [ ] 화면 → JS → API → DB·모델 → 응답의 연결을 기능 하나로 설명함

작성한 파일·함수와 실행한 입력·결과를 짧게 기록합니다. 전체 앱의 적용 과제는 [내 프로젝트로 바꾸는 응용](../my-app/PROJECT-PRACTICE.md)에서 이어갑니다.

## 복습을 마친 다음

[마지막 챕터 다시 보기](19-history-and-few-shot/README.md) · [다음 학습 단계](../my-app/PROJECT-PRACTICE.md)
