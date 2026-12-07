# FastAPI와 DB 통합 · 6시간

[전체 목차](../README.md) · [환경 준비](../SETUP.md)

Part 02의 DB 함수를 FastAPI에 연결합니다. 요청 도구 → FastAPI → Supabase 흐름을 Swagger와 Python HTTP 예제로 확인합니다. 모델은 사용하지 않습니다.

| 단원 | 먼저 실행 | 직접 해 보기 | 시간 |
|---|---|---|---|
| [05. FastAPI로 같은 메모 CRUD](05-api-and-db/README.md) | [예제](05-api-and-db/example.py) | [실습](labs/05-api-and-db/README.md) | 6시간 |

단원 설명 → example.py → 실습 practice.py → 기록 review.md → 답안 solution.py 순서로 사용합니다. 실행 전 각 단원의 서버·DB·모델 준비를 확인합니다.

## 앞 단계와 비교

| 비교 | Part 02: DB 직접 연결 | Part 03: API·DB 통합 |
|---|---|---|
| 실행 경로 | Python → Supabase | Swagger·Python → FastAPI → Supabase |
| 서버 | 필요 없음 | 04의 app.py 실행 |
| 저장 테이블 | learning_notes | 같은 learning_notes |
| 생성 입력 | title·content | 같은 title·content를 JSON 본문으로 전송 |
| 확인 결과 | Python 반환 행 | HTTP 상태와 반환 행 |

같은 DB를 사용하므로 Part 02에서 만든 메모를 이번 GET /notes에서도 볼 수 있습니다. 각 예제는 자체 연습 메모를 만들 수 있으며, 임시 메모 /practice/notes의 자료는 별개입니다. 새 DB나 테이블을 추가하지 않습니다.

## 충분히 연습할 부분

같은 DB를 Python 직접 연결과 HTTP 요청으로 번갈아 다루고, ID·상태 코드·저장 결과를 확인합니다.
