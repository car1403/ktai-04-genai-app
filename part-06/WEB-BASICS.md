# 화면과 API를 처음 연결할 때

[Part 목차](README.md)

## 파일마다 하는 일

| 파일 | 담당 |
|---|---|
| app.py | HTML을 보낼 주소와 기존 API를 제공 |
| web/*.html | 입력창·버튼·메뉴·결과 영역 |
| web/style.css | 화면의 모양 |
| web/common.js | fetch 요청과 JSON 응답 처리 |
| web/notes.js·chat.js·history.js | 각 버튼의 동작과 결과 표시 |

## 화면 이동과 데이터 요청

```html
<!-- /chat에 접속하면 FastAPI가 chat.html을 보냅니다. -->
<a href="/chat">AI 질문 화면으로 이동</a>
```

```javascript
// 화면은 그대로 두고 JSON 데이터만 받습니다.
const result = await apiRequest('GET', '/health');
document.getElementById('status').textContent = result.status;
```

위 JavaScript는 예제의 async 함수 안에서 사용합니다. a는 다른 화면으로 이동하고, fetch는 화면을 유지한 채 API에 요청합니다. 서버가 HTML을 반환하는 주소와 JSON을 반환하는 주소를 구분합니다.

| 화면 주소 | 화면에서 사용하는 API |
|---|---|
| /about (16단원) | GET /health |
| /memo (17·19단원) | GET·POST /notes, PUT·DELETE /notes/{note_id} |
| /chat (18·19단원) | POST /api/answer, 저장 재시도는 POST /api/logs |
| /history (18·19단원) | GET /api/logs, 19단원은 /api/feedback·/api/examples 추가 |

## POST의 입력과 응답

입력창에서 읽은 값을 JavaScript 객체로 모읍니다. JSON.stringify는 그 객체를 전송할 문자열로 바꾸고, response.json()은 응답을 다시 객체로 읽습니다.

```javascript
const data = {title: '첫 메모', content: '화면에서 저장'};
const note = await apiRequest('POST', '/notes', data);
console.log(note.id);
```

이 코드는 17단원처럼 해당 API가 있는 서버에서 async 함수 안에 작성합니다. 브라우저의 Console 출력과 화면 출력은 서로 다릅니다. 화면에 보여 주려면 textContent로 결과 영역에 넣습니다.

## 폴더를 제공하는 코드

```python
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

WEB = Path(__file__).resolve().parent / "web"
app.mount("/static", StaticFiles(directory=WEB), name="static")

@app.get("/chat", include_in_schema=False)
def chat_page():
    return FileResponse(WEB / "chat.html")
```

이 코드는 FastAPI의 app 객체를 만든 뒤에 연결합니다. StaticFiles는 /static/style.css 같은 주소를 실제 web 폴더의 파일로 연결합니다. FileResponse는 특정 HTML 파일을 보냅니다. 화면용 주소는 Swagger 목록에서 숨겼지만 브라우저에서는 열 수 있습니다.

## 문제가 생기면

| 현상 | 확인 |
|---|---|
| 화면이 안 열림 | 서버 Terminal, 현재 챕터, 주소와 포트 |
| 꾸밈이나 버튼 동작이 없음 | /static/style.css·JS가 404인지, 브라우저 새로고침 |
| 422 | 입력 필드·길이·UUID·true/false·허용 유형 |
| 메모가 없음 | 같은 프로젝트의 DB와 조회한 최근 20건인지 |
| 저장한 대화가 안 보임 | save 선택, 응답의 저장 상태, 기록 새로고침 |
| 답변은 있지만 저장 실패 | 답변 유지 상태에서 ‘같은 답변 저장 재시도’ 사용 |
| 화면 이동 후 입력값이 사라짐 | 아직 서버에 저장하지 않은 폼 값은 새 화면에서 유지하지 않음 |

화면에는 서버용 키를 넣지 않습니다. .env는 Python 서버만 읽고, 화면은 서버 API를 호출합니다. 서버와 화면을 같은 주소로 제공하므로 별도의 화면 개발 서버나 CORS 설정은 사용하지 않습니다.
