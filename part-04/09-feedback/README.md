# 예시로 사용할 상담 기록 선택 · 1시간

[파트 목차](../README.md) · [실습](../labs/09-feedback/README.md)

## 준비와 목표

04 서버·Supabase와 저장된 상담 기록을 준비합니다. 기존 피드백 기능으로 Part 05에서 재사용할 기록을 선택합니다. 이 작업은 새 모델을 호출하지 않고 같은 ID의 helpful 값만 수정합니다.

| 값 | 이번 실습에서의 사용 |
|---|---|
| true / Python True | few-shot 예시로 사용할 기록으로 선택 |
| false / Python False | 예시 선택에서 제외 |
| null / Python None | 아직 선택하지 않음 |

웹 버튼의 이름은 ‘도움 됨’·‘도움 안 됨’입니다. 이번에는 기록을 선택·해제하는 기능과 DB 값 변경을 확인합니다.

## 1. 웹에서 선택

저장에 성공한 실제 답변 아래의 **도움 됨**을 누릅니다. 저장되지 않은 답변에는 버튼이 보이지 않습니다. **기록 새로고침**으로 같은 질문의 helpful 값이 바뀌는지 봅니다. 해제할 때는 도움 안 됨을 누릅니다.

## 2. 기존 기록을 Swagger에서 선택

1. GET /api/logs?limit=10으로 최근 기록을 조회합니다.
2. status가 answered이고 원하는 category인 기록의 id를 복사합니다.
3. POST /api/feedback → Try it out에서 아래 id를 실제 값으로 바꿉니다.

```json
{"record_id": "본인이_복사한_UUID", "helpful": true}
```

4. Execute 후 200 응답에서 같은 id와 helpful=true를 확인합니다.
5. GET 목록·Table Editor에서 같은 값인지 확인합니다.

true·false에는 따옴표를 붙이지 않습니다. 문자열 "false"나 잘못된 UUID를 보내면 422입니다. 형식이 맞아도 없는 ID면 404, DB 요청 실패면 503입니다.

## 3. Python 예제

[example.py](example.py)는 최근 성공 기록 하나의 ID·질문·답변을 보여 줍니다. helpful 설정을 확인하고 실행 중 y를 입력하면 저장합니다. Enter로 건너뛸 수 있습니다. 기본 예제는 True, practice.py는 False를 사용합니다.

첫 성공 기록을 자동으로 고르므로 특정 기록을 선택하려면 Swagger에서 실제 ID를 지정하세요. 실행 후 GET 목록으로 변경 결과를 확인합니다.

## Part 05로 연결

같은 문의 유형·status=answered·helpful=true인 기록을 최신순 최대 두 건 가져옵니다. 선택을 해제하면 다음 조회부터 제외됩니다. Part 05 실습 전에 사용할 문의 유형의 기록을 한 건 이상 선택해 둡니다.
