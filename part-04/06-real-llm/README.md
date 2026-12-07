# 실제 LLM 연결 · 3시간

[파트 목차](../README.md) · [연결 랩](../labs/06-real-llm/README.md)

## 준비

[SETUP의 모델 준비](../../SETUP.md#6-실제-모델-준비--part-04부터)에서 01~03에 사용한 모델 하나를 설정하고 서버를 다시 시작합니다. 먼저 **save=false·few_shot=false**로 모델 연결만 확인합니다. 이 설정에서는 Supabase에 기록을 저장하거나 예시를 조회하지 않습니다.

실행마다 실제 모델 요청 1건이 발생합니다. provider는 openai·gemini·qwen·kt 중 준비된 하나입니다.

## 1. Swagger에서 질문

/docs의 **Part 04·05 · 실제 LLM 상담 → POST /api/answer**에서 Try it out을 누르고 입력합니다. provider는 본인의 설정에 맞춥니다.

```json
{
  "question": "이번 달 요금이 얼마나 늘었나요?",
  "category": "요금",
  "provider": "openai",
  "save": false,
  "few_shot": false
}
```

Execute를 누른 뒤 실제 응답을 기다립니다. record.status·answer·model에서 모델 호출 결과와 반환 문자열을 확인합니다.

## 2. 응답 읽기

| 항목 | 의미 |
|---|---|
| record.id | 이번 질문·답변의 새 식별자. 아직 DB에 저장됐다는 뜻은 아님 |
| record.answer | 실제 모델이 작성한 문장 |
| record.model | 실제 사용 모델 ID |
| record.status | answered는 모델 응답 성공, error는 호출 실패 |
| saved | DB 저장 성공 여부. 지금은 false가 정상 |
| storage_error | 저장을 시도했지만 실패했을 때 안내 |

모델 응답 성공과 DB 저장 성공을 구분합니다. 지금은 저장을 끄고 모델이 반환한 문자열과 실제 모델명을 확인합니다.

## 3. 질문·자료·규칙이 합쳐지는 곳

[common/service.py](../../common/service.py)가 다음 세 가지를 구성하고 [providers.py](../../common/providers.py)가 모델에 보냅니다.

- [data/prompt.txt](../../data/prompt.txt): 지켜야 할 상담 규칙
- [data/evidence.json](../../data/evidence.json): 문의 유형별 기본 사실
- request.question: 지금 답할 질문

evidence를 요청에서 생략하면 유형별 기본 자료를 사용합니다. 직접 문자열을 보내면 그 자료를 사용하고, 빈 문자열이면 자료 없는 상황을 시험합니다.

## 4. Python으로 실행

[example.py](example.py)의 provider를 맞추고 04 가상환경으로 실행합니다. question을 한 번 바꿔 실제 응답·모델명을 확인합니다. 매번 재실행하면 새 모델 요청이 발생합니다.

| 결과 | 확인할 것 |
|---|---|
| 200·answered·saved=false | 모델 연결 성공, 저장은 아직 하지 않음 |
| 422 | 입력 필드·문의 유형·provider 확인 |
| 400 | prompt.txt·evidence.json 확인. 기본 자료는 문의 유형별 문자열이어야 함 |
| 502·error | 모델 ID·키·한도·로컬 모델 실행 상태 확인 |

설정을 바꿨다면 서버를 재시작합니다. 다음 [저장 단원](../07-prompt-and-storage/README.md)에서 save를 켭니다.
