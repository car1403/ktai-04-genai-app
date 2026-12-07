# 모델과 오류

[목차](README.md) · [설정](SETUP.md)

02에서 실제 연결한 모델 ID·키를 사용합니다. OpenAI·Gemini는 실제 API 요청, Qwen·KT는 기존 Ollama 모델 요청입니다. 지원 모델·단가·한도는 수업 전에 제공사에서 확인합니다.

제공사 오류 메시지에 모델을 찾을 수 없다는 안내가 있으면 모델 ID·권한을, 한도 오류는 사용량을, 로컬 실패는 컨테이너·모델·포트를 확인하세요. 앱에서는 모델 호출 실패를 HTTP 502로 돌려줍니다. .env를 바꾸면 서버를 다시 실행합니다. 모델 출력이 한도에서 잘리면 정상 답변으로 저장하지 않습니다.

## 파트별 API

Part 02는 Python이 Supabase SDK로 직접 연결하는 단계이며 별도의 FastAPI 주소를 사용하지 않습니다. /notes API는 Part 03에서 배웁니다.

| 파트 | 주소 | 준비 |
|---|---|---|
| 01 | GET /health, POST /api/echo | 서버만 실행 |
| 01 | POST·GET /practice/notes, GET·PUT /practice/notes/{note_id} | 메모리 임시 저장 |
| 03 | POST·GET /notes, GET·PUT·DELETE /notes/{note_id} | Supabase 키·learning_notes |
| 04 | POST /api/answer | 실제 모델 설정. save=true이면 DB 설정도 필요 |
| 04 | GET·POST /api/logs, POST /api/feedback | Supabase 키·ktai_chat_logs |
| 05 | GET /api/examples?category=요금 | Supabase의 선택한 상담을 최대 두 건 조회 |
| 05 | POST /api/answer에 few_shot=true | 실제 모델과 Supabase 상담 기록 |

`/api/echo`는 question·category만 받습니다. `/api/answer`는 provider·evidence·save·few_shot을 추가로 받습니다. evidence를 생략하면 유형별 기본 자료를, 빈 문자열이면 자료 없음을 전달합니다. save와 few_shot의 기본값은 false입니다.

few_shot=true이면 같은 유형·status=answered·helpful=true인 DB 기록을 최대 두 건 조회합니다. 응답의 few_shot.used_count와 few_shot.examples에 실제 사용 결과가 나옵니다. 0건이면 기본 프롬프트로 답하며, DB 조회 오류는 모델 호출 전에 503으로 응답합니다. save=false여도 예시 조회를 위한 DB 연결은 필요합니다.

입력 검증은 422, 없는 메모·상담 ID는 404, 기본 자료·프롬프트 파일 설정 오류는 400, 모델 실패는 502, DB 작업·few-shot 예시 조회 실패는 503입니다. 모델 응답 성공 뒤 저장만 실패하면 200 응답과 storage_error를 함께 확인합니다.
