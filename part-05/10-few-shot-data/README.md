# DB에서 선택한 상담을 예시로 사용 · 3시간

[파트 목차](../README.md) · [실습](../labs/10-few-shot-data/README.md)

## 무엇을 하나요?

Part 04에서 저장한 질문·답변 중 선택한 기록을 가져와 새 요청의 프롬프트에 넣습니다. few-shot은 질문·답변 몇 쌍을 예시로 넣는 방법입니다. 모델 재학습이나 pgvector 검색은 하지 않습니다.

과거 기록은 답변 방법의 예시이고, 이번 요청의 evidence는 현재 질문의 자료입니다. 두 영역이 프롬프트 안에서 나뉘는지와 실제로 모델 요청이 발생하는지 확인합니다.

## 1. 예시 기록 준비

04 서버와 Supabase·실제 모델 설정이 필요합니다. Part 04에서 선택한 기록이 있으면 그대로 사용합니다.

1. 웹 http://127.0.0.1:8000 을 엽니다.
2. 유형을 요금으로 선택하고 기본 자료 사용·상담 기록 저장을 켭니다. 예시 사용은 아직 끕니다.
3. 연습 질문을 보내 실제 응답과 저장 성공 여부를 확인합니다. 이 단계는 모델 요청 1건입니다.
4. **도움 됨**을 눌러 해당 기록을 예시로 선택합니다.
5. GET /api/logs 또는 Table Editor에서 같은 ID의 category·status·helpful 값을 확인합니다.

기존 기록은 [이전 단원](../../part-04/09-feedback/README.md)의 POST /api/feedback으로 선택할 수 있습니다. 한 건만 있어도 실습할 수 있습니다.

## 2. 예시 조회

/docs의 **Part 05 · 선택한 상담 기록 재활용 → GET /api/examples**에서 Try it out → category에 요금 → Execute를 누릅니다.

| 조건 | 가져오는 기록 |
|---|---|
| category가 현재 문의와 같음 | 같은 유형 |
| status=answered | 모델 응답 성공 기록 |
| helpful=true | 예시로 선택한 기록 |
| created_at 내림차순, 최대 2건 | 최근 기록부터 최대 두 건 |

응답에는 id·category·question·evidence·answer·created_at이 나옵니다. 조건에 맞는 행이 없으면 []입니다. [check_few_shot.sql](../../data/check_few_shot.sql)을 SQL Editor에서 실행해 같은 조회 조건을 볼 수 있습니다. 기존 테이블을 쓰므로 새 테이블은 필요하지 않습니다.

## 3. 예시를 포함해 모델 요청

POST /api/answer에 아래 본문을 보냅니다. provider는 준비된 제공사로 바꿉니다.

```json
{
  "question": "이번 달 요금을 안내해 주세요.",
  "category": "요금",
  "provider": "openai",
  "evidence": "이번 달 총액은 11,000원입니다.",
  "save": false,
  "few_shot": true
}
```

| 응답 항목 | 확인할 내용 |
|---|---|
| record.status·record.answer | 모델 응답 성공 여부와 반환 문자열 |
| few_shot.used_count | 실제 포함한 예시 수 |
| few_shot.examples | 포함한 과거 기록의 ID·질문·답변 |
| saved | 지금은 save=false라 false가 정상 |

서버 Terminal에서 **답변 방법 예시 → 지금 답할 문의** 순서로 요청 입력이 구성되는지 확인합니다. 예시가 현재 자료·질문과 구분되어 들어갑니다.

## 4. Python과 웹

[example.py](example.py)는 예시를 조회하고 실제 모델을 한 번 호출합니다. 웹의 **DB에서 선택한 상담 예시 사용**도 같은 API를 사용합니다. 화면에는 사용한 예시 수가 표시됩니다.

처리 흐름은 [storage.py](../../common/storage.py)의 DB 조회 → [few_shot.py](../../common/few_shot.py)의 문자열 구성 → [service.py](../../common/service.py)의 현재 질문 추가 → 실제 모델 호출입니다.

## 빈 결과와 오류

| 상태 | 동작 |
|---|---|
| 선택 기록이 2건 이상 | 최근 2건 포함 |
| 1건 | 1건만 포함 |
| 0건 | 예시 없이 기본 프롬프트로 요청, used_count=0 |
| few_shot=false | 예시 DB 조회 생략 |
| 예시 DB 조회 실패 | 503, 모델 호출 전 연결부터 확인 |
| 모델 요청 실패 | 502 |

save=false여도 few_shot=true이면 DB에서 예시를 읽으므로 Supabase 연결이 필요합니다. 다음 단원에서 예시 없는 요청과 포함한 요청을 나란히 실행합니다.
