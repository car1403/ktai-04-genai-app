# 직접 만들기: 안내 화면 추가

[챕터로 돌아가기](README.md) · [웹 기초](../WEB-BASICS.md)

## 목표

직접 만든 /help 화면으로 이동하고 다시 처음 화면으로 돌아옵니다.

| 파일 | 바꿀 곳 |
|---|---|
| app.py | 새 help_page 함수와 GET /help |
| web/help.html (새 파일) | 앱 사용 순서와 메뉴 링크 |
| web/index.html·about.html | /help로 이동하는 a 링크 |

1. about.html의 기본 구조를 읽고 help.html을 만듭니다.
2. app.py에서 FileResponse로 help.html을 보내는 함수를 작성합니다.
3. 각 화면의 메뉴에 href="/help" 링크를 추가합니다. 필요 없는 서버 확인 JS는 도움말 화면에서 불러오지 않습니다.
4. 자신의 앱 이름과 사용 순서를 직접 작성합니다.

완료 조건:

- [ ] / → /help → /about → / 순서로 이동 가능
- [ ] 주소창에 /help를 직접 입력하거나 새로고침해도 열림
- [ ] 브라우저의 뒤로 가기도 사용 가능
- [ ] HTML 파일명과 화면 주소가 연결되는 Python 함수를 설명함

프로젝트 연결: 사용자가 첫 화면에서 무엇을 눌러야 하는지 자신의 말로 안내합니다.
