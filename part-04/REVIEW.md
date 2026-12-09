# Part 04 · my-app 통합 복습

[Part 목차](README.md) · [내 프로젝트 안내](../my-app/README.md)

챕터별 실행과 코드 수정을 마친 뒤 진행합니다. 앞 Part에서 만든 my-app 파일을 유지하고 이번 기능을 추가합니다.

이번에 작성할 파일은 [my-app 안내](../my-app/README.md)에서 엽니다. 파일의 번호 주석 아래에 실제 코드를 작성하고, 아직 배우지 않은 영역은 다음 Part까지 주석으로 남겨 둡니다.

## 직접 작성할 것

대상 파일: `llm.py, chat_store.py, app.py, sql/02-chat-logs.sql`

실제 모델 함수를 만든 뒤 /api/answer에 연결합니다. 대화 저장·조회·예제 선택 기능을 추가하고 상담 테이블 SQL을 실행합니다.

챕터 파일을 import하지 말고 배운 함수·클래스를 자신의 파일에 작성합니다. import는 파일 맨 위에 모으고, 같은 이름의 함수나 같은 주소를 중복으로 남기지 않습니다.

## 합치는 순서

1. my-app에 llm.py를 만들고 [10단원](10-call-llm/README.md)의 ask_llm을 직접 작성합니다. 자신의 제공사부터 읽습니다.
2. [11단원 SQL](11-answer-and-save/sql/02-chat-logs.sql)을 my-app/sql/02-chat-logs.sql에 정리합니다. 챕터 실습에서 같은 테이블을 만들었다면 재생성할 필요는 없습니다.
3. chat_store.py에 make_record·save_chat·list_chats·select_chat을 작성합니다. DB 연결은 기존 my-app/db.py의 get_client를 사용합니다.
4. 기존 app.py의 /notes·/item은 유지합니다. [12단원 app.py](12-history-and-selection/app.py)에서 QuestionInput·ChatRecord·FeedbackInput과 /api/answer·/api/logs·/api/feedback 함수를 추가합니다.
5. import는 맨 위에 합칩니다. /health와 두 예외 처리 함수는 이미 있으므로 중복 작성하지 않습니다.
6. POST /api/answer를 save=true로 실행한 뒤 GET /api/logs에서 ID를 찾습니다. POST /api/feedback에 `{"record_id":"복사한 UUID","helpful":true}`를 보내 예제로 선택합니다.

llm.py와 chat_store.py는 함수 본문뿐 아니라 맨 위의 import와 초기화 코드도 함께 작성합니다. 예를 들어 llm.py의 load_dotenv()가 빠지면 .env의 모델 설정을 읽지 못할 수 있습니다.

app.py에는 다음 import를 추가합니다. BaseModel·Field·UUID·ConfigDict·field_validator·Query 등 기존 이름은 다시 작성하지 않습니다.

```python
from typing import Literal
from pydantic import StrictBool
from llm import ask_llm
import chat_store
```

`record_id`에는 응답의 record 안에 있는 id 값만 넣습니다. 따옴표가 포함된 JSON 전체나 메모의 note_id를 넣지 않습니다.

## 실행과 확인

실제 질문 한 건을 save=true로 저장하고, 목록에서 같은 ID를 찾은 뒤 helpful=true로 선택합니다. 조회·선택은 모델을 호출하지 않습니다.

[my-app 실행 안내](../my-app/README.md)에 따라 실행합니다. 챕터 서버는 먼저 종료합니다. .env는 과정 최상위의 설정을 그대로 사용합니다.

## 막혔을 때

먼저 이번 Part의 실행 코드를 다시 읽습니다. 통합 위치가 헷갈리면 [Part 04 종료 시점 참고](../reference/12-history-and-selection/README.md)와 자신의 코드를 비교합니다. 참고 폴더를 내 서버 대신 실행할 필요는 없습니다.

## 내 코드 완료 조건

- [ ] 자신의 제공사로 실제 답변을 받음
- [ ] save 선택에 따른 DB 저장과 상담 ID를 확인함
- [ ] 대화 목록 조회·예제 선택이 모델을 재호출하지 않는 위치를 설명함

작성한 파일·함수와 실행한 입력·결과를 짧게 기록합니다. 전체 앱의 적용 과제는 [내 프로젝트로 바꾸는 응용](../my-app/PROJECT-PRACTICE.md)에서 이어갑니다.

## 복습을 마친 다음

[마지막 챕터 다시 보기](12-history-and-selection/README.md) · [다음 학습 단계](../part-05/README.md)
