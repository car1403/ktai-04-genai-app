# 상담 규칙과 질문·답변 저장 · 3시간

[파트 목차](../README.md) · [연결 랩](../labs/07-prompt-and-storage/README.md)

## 목표와 준비

직전 단원에서 실제 모델 응답을 확인했습니다. 이제 같은 요청에 `save=true`를 넣어 질문·답변을 Supabase에 저장합니다. Part 02의 두 테이블과 서버용 키, Part 04의 모델 설정이 필요합니다.

대화 저장은 **사용자 질문 하나와 모델 답변 하나를 한 행으로 저장**하는 범위입니다. 과거 대화를 다음 질문에 자동으로 보내지는 않습니다.

## 1. 실제 상담을 저장하기

서버를 켜고 [example.py](example.py)를 04 가상환경으로 실행합니다. provider는 준비된 제공사로 바꿉니다. 실제 모델 요청 1건과 DB 저장·목록 조회가 발생합니다.

```json
{
  "question": "지난달보다 오른 원인을 확정해서 알려 주세요.",
  "category": "요금",
  "provider": "openai",
  "save": true
}
```

Swagger의 `POST /api/answer`에서도 같은 요청을 보낼 수 있습니다. 응답의 `record.answer`, `record.model`, `record.id`, `saved`를 확인합니다. `saved=true`이면 Supabase Table Editor의 `ktai_chat_logs`에서 같은 ID를 찾습니다.

| 열 | 저장하는 내용 |
|---|---|
| id | Python이 먼저 만든 상담 UUID |
| question·answer | 실제 사용자 질문·실제 모델 답변 |
| category·provider·model | 문의 유형과 사용 모델 |
| evidence | 이번 답변에 제공한 사실 자료 |
| status·error_message | 모델 성공 또는 실패 내용 |
| elapsed_seconds·created_at | 모델 호출 소요 시간·기록 시각 |
| helpful | 이후 웹에서 남길 도움 여부 |

## 2. 저장된 대화 조회하기

`GET /api/logs?limit=5`를 실행합니다. 가장 최근 기록에서 방금 질문·답변·ID가 일치하는지 확인합니다. FastAPI 서버를 재시작한 뒤 다시 조회해도 Supabase 기록은 남습니다. Part 01의 임시 메모와 비교하세요.

## 3. 프롬프트 수정과 실패 구분

[data/prompt.txt](../../data/prompt.txt)는 상담 규칙, [data/evidence.json](../../data/evidence.json)은 유형별 기본 사실입니다. 질문이나 자료를 바꿔 재실행하면 새 요청에 반영됩니다. 새 상담 ID가 생기는지 확인합니다.

서버 Terminal에서 지시·자료·질문이 합쳐진 입력을 확인합니다. 모델 요청 성공과 DB 저장 성공을 별도로 확인합니다.

| 결과 | 뜻과 대응 |
|---|---|
| 200·status=answered·saved=true | 모델 응답과 DB 저장 성공 |
| 200·answered·saved=false·storage_error 있음 | 답변은 성공, DB 저장 실패. 받은 record를 저장만 재시도 |
| 502·status=error | 모델 호출 실패. save=true이면 실패 기록도 저장 시도 |
| 422 | 요청 형식 오류. 모델 호출 전 입력부터 수정 |

## 4. 모델 재호출 없이 저장만 재시도

[save-ai-answer.py](save-ai-answer.py)는 실제 답변 생성 → 저장 → 최근 기록 조회 흐름입니다. DB 저장만 실패하면 같은 record를 `POST /api/logs`에 보내 재시도합니다. 질문을 다시 `/api/answer`로 보내면 모델 요청이 다시 발생하고 다른 답변·ID가 생깁니다.

Swagger에서 직접 재시도하려면 다음 순서로 합니다.

1. `/api/answer` 응답에서 **record 안쪽 객체만** 복사해 둡니다. id·question·answer 등 그 안의 필드는 그대로 유지합니다.
2. DB 설정을 고치고 필요한 경우 서버를 다시 시작합니다.
3. POST /api/logs → Try it out의 본문에 복사한 객체를 넣고 Execute를 누릅니다.
4. 200 응답과 GET 목록에서 같은 id가 저장됐는지 확인합니다.

응답 전체의 saved·storage_error·few_shot까지 본문에 넣으면 입력 오류가 납니다. 저장 API는 record 객체만 받습니다. 예제 파일의 질문 생성 부분까지 다시 실행하지 않는 것이 핵심입니다.

같은 ID를 다시 저장해도 기존 상담과 피드백은 덮어쓰지 않습니다. 저장이 필요 없는 시험은 `save=false`로 진행합니다. 다음 [웹 화면 단원](../08-browser-ui/README.md)에서 이 흐름을 버튼으로 확인합니다.
