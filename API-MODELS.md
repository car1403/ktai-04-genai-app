# 내가 구현할 API와 모델

[전체 목차](README.md) · [설정](SETUP.md)

| 시점 | 직접 만드는 API |
|---|---|
| 01 | GET /health |
| 02 | POST·GET·PUT·DELETE /item |
| 03 | POST·GET /notes, GET·PUT·DELETE /notes/{note_id}, 메모리 저장 |
| 08 | 같은 /notes 주소를 DB 함수 호출로 교체 |
| 09 | 입력 검사·404·503 처리 |
| 11 | POST /api/answer, 모델 호출·선택 저장 |
| 12 | GET·POST /api/logs, POST /api/feedback |
| 13 | example_demo.py로 DB 예제 조회 (서버 없음) |
| 14 | prompt_demo.py로 Few-shot 구성과 모델 호출 (서버 없음) |
| 15 | few_shot 질문 API·GET /api/examples·선택 웹 연결 |

Part 02의 Python SDK 프로그램은 FastAPI 주소를 호출하지 않습니다. 각 주소는 해당 챕터의 app.py에 있습니다. my-app에서는 Part 복습 때 직접 추가합니다.

11단원부터 question·category·provider·evidence·save를 받습니다. 14단원에서는 단독 프로그램으로 프롬프트를 만들고, 15단원과 Part 05 복습에서 API에 few_shot을 추가합니다. evidence를 생략하면 빈 문자열입니다. 모델명·텍스트·저장 여부는 API 응답에 남깁니다.

save=false면 새 상담을 저장하지 않습니다. few_shot=true이면 예시 조회를 위해 DB 연결이 필요합니다. 예시 0건은 기본 입력, DB 조회 실패는 503입니다. 모델 실패는 502, 모델 성공 뒤 저장만 실패하면 200과 storage_error를 반환하도록 직접 구현합니다.

모델 SDK 요청은 llm.py에 직접 작성합니다. OpenAI·Gemini는 실제 API, Qwen·KT는 기존 Ollama 연결입니다. 키·모델 ID는 앞 과정에서 연결한 값을 재사용합니다.

## Part 06 화면 주소

[화면과 API 연결](part-06/WEB-BASICS.md)에서 주소별 역할을 봅니다. /는 처음 화면, /memo는 CRUD 화면, /chat은 LLM 질문, /history는 기록·예제 선택 화면입니다. 16~19단원에서 하나씩 추가하며 기존 /notes·/api/* JSON API는 그대로 사용합니다.
