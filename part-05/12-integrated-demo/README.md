# 처음부터 끝까지 통합 실행 · 4시간

[파트 목차](../README.md) · [실습](../labs/12-integrated-demo/README.md)

## 준비

04 서버·Supabase·실제 모델을 준비합니다. 사용할 문의 유형의 상담 기록을 한 건 이상 선택해 둡니다. 이번에는 요청 → DB CRUD → 모델 응답 → 상담 저장·조회 → 예시 재사용이 이어지는지 확인합니다.

## 1. 실행할 질문 선택

[data/demo-questions.json](../../data/demo-questions.json)에 요금·배송·계정 질문이 있습니다. 각 항목은 id·category·question·evidence로 구성됩니다.

[example.py](example.py)의 provider를 맞추고 question_index를 고릅니다. 0은 첫 질문, 1은 두 번째 질문입니다. 별도 정답이나 채점 항목은 없습니다.

## 2. 통합 예제 실행

04 가상환경으로 example.py를 실행합니다. **실제 모델 요청 1건·예시 DB 조회·상담 저장·최근 기록 조회**가 발생합니다. 다시 실행하면 새 요청과 ID가 생깁니다.

| 응답 | 확인할 내용 |
|---|---|
| record.status | answered이면 모델 응답 성공 |
| record.answer·record.model | 실제 반환 문자열·사용 모델 |
| record.id | 새 상담의 식별자 |
| saved·storage_error | DB 저장 여부·저장 실패 안내 |
| few_shot.used_count·examples | 실제 포함한 예시 수·기록 |

최근 목록에 같은 id·question·answer가 보이고 Table Editor에도 같은 행이 있는지 확인합니다. 예시가 0건이면 현재 유형의 선택 기록이 있는지 확인합니다.

## 3. Swagger와 웹으로 전체 흐름 실행

1. Part 03의 POST /notes로 메모를 만들고 같은 ID로 조회·수정·삭제합니다.
2. 웹에서 새 질문을 보내 모델 응답을 받고 상담 기록을 저장합니다.
3. GET /api/logs와 Table Editor에서 같은 상담 ID를 찾습니다.
4. POST /api/feedback으로 helpful=true를 설정합니다.
5. GET /api/examples에서 해당 유형의 선택 기록을 확인합니다. 최대 두 건이므로 최근 선택 기록의 순서도 봅니다.
6. few_shot=true로 다른 질문을 보내 응답의 사용 예시 수·ID를 확인합니다.

## 4. 실패 위치 구분

422는 입력 형식, 502는 모델 연결, 503은 DB 요청을 확인합니다. 답변 생성 뒤 저장만 실패하면 storage_error를 보고 같은 record로 저장만 재시도합니다. /api/answer를 다시 호출하면 모델 요청이 다시 발생합니다.

## 실습 기록

review.md에 각 단계의 요청·상태·반환 내용·상담 ID·저장 여부·사용 예시를 적습니다. outputs의 관찰 파일도 보관합니다. 키와 .env는 제출하지 않습니다.

04에서는 저장한 상담을 예시로 재사용했습니다. 다음 05 과정에서는 문서를 pgvector에 넣고 검색하는 RAG로 이어갑니다.
