# 16 · 화면 이동과 서버 상태 확인 · 1시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [my-app 복습](../REVIEW.md)

## 이번에 만들 화면

처음 화면 → 서버 확인 화면 → 확인 버튼 → GET /health → 결과 표시

각 챕터는 독립 실행합니다. app.py와 web 파일이 모두 들어 있어 앞 폴더의 Python 파일을 복사할 필요가 없습니다. 기존 서버는 Ctrl+C로 종료합니다.

## 준비

[Python 환경 설정](../../SETUP.md)을 완료합니다. 추가 패키지는 없으며 과정 최상위의 .venv·.env를 사용합니다.

DB와 LLM 없이 실행합니다. 화면을 열어 보는 첫 연습입니다.

## 실행하기

과정 최상위에서 새 Terminal을 엽니다.

Windows PowerShell:

```powershell
cd part-06\16-page-navigation
..\..\.venv\Scripts\python.exe -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

macOS:

```bash
cd part-06/16-page-navigation
../../.venv/bin/python -m uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

브라우저에서 http://127.0.0.1:8000 을 엽니다. HTML 파일을 직접 열거나 Live Server로 실행하지 않습니다. FastAPI가 HTML과 API를 같은 주소에서 제공합니다.

## 화면에서 실습하기

1. 처음 화면에서 ‘서버 확인’을 누릅니다. 주소가 /about으로 바뀝니다.
2. ‘서버 상태 확인’을 누르면 status: ok가 표시됩니다.
3. 메뉴의 ‘처음’을 눌러 돌아옵니다. 화면 이동은 a 태그, 데이터 조회는 fetch라는 차이를 봅니다.

## 코드 읽는 순서

| 위치 | 역할 |
|---|---|
| `app.py의 home·about_page` | 각 주소에 HTML 파일을 보냄 |
| `index.html·about.html` | a의 href로 화면 이동 |
| `status.js` | 버튼 클릭 → GET /health → textContent |

web/common.js의 apiRequest는 fetch 요청과 JSON 응답 처리를 모아 둔 함수입니다. 각 화면의 JS에서 메서드·주소·입력값을 넘깁니다. async·await는 서버 응답을 기다린 뒤 다음 줄을 실행하는 데 사용합니다.

HTML의 id → JavaScript의 getElementById → API 요청 → 응답의 textContent 순서로 한 기능을 따라 읽습니다. 텍스트는 HTML 코드로 삽입하지 않고 글자로 표시합니다.

## 직접 수정하기

/help 주소와 help.html을 직접 만들고 두 화면의 메뉴에서 이동할 수 있게 하세요.

먼저 원본 실행을 확인하고, 해당 함수나 HTML 한 부분을 수정한 뒤 다시 실행합니다. 수정한 화면은 브라우저에서 새로고침합니다. 이전 JS가 보이면 강력 새로고침을 사용합니다.

## 실행 코드

- [app.py](app.py)
- [web/about.html](web/about.html)
- [web/common.js](web/common.js)
- [web/index.html](web/index.html)
- [web/status.js](web/status.js)
- [web/style.css](web/style.css)

## 프로젝트로 이어가기

응용 과제의 완료 조건을 실행하고, [my-app 통합 응용](../../my-app/PROJECT-PRACTICE.md)에서 자신의 앱에 반영합니다. 화면 문구뿐 아니라 요청·응답이 바뀌는 기능도 직접 작성합니다.

## 학습 이동

[이전 단계](../../part-05/REVIEW.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../17-notes-screen/README.md)
