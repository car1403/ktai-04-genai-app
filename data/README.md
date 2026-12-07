# DB와 실행용 자료

[전체 목차](../README.md)

| 파일 | 사용하는 곳 |
|---|---|
| schema.sql | Part 02에서 learning_notes·ktai_chat_logs 생성 |
| check_setup.sql | 테이블·열·기본값·행 개수 확인 |
| evidence.json | 유형별 기본 자료. 요청의 evidence를 생략하면 사용 |
| prompt.txt | 모델 요청에 포함할 공통 지시 |
| demo-questions.json | 마지막 통합 실행용 질문·자료 |
| check_few_shot.sql | Part 05의 선택 기록 조회 조건·최대 2건 확인 |

## 두 테이블의 역할

learning_notes는 제목·내용으로 DB CRUD를 연습하는 테이블입니다. Part 02는 Python 직접 연결, Part 03은 같은 테이블을 FastAPI로 다룹니다.

ktai_chat_logs는 Part 04에서 실제 질문·답변·모델·상태·시간을 저장합니다. helpful은 이번 실습에서 예시 선택·해제에 사용합니다. answered는 모델 응답 성공, error는 모델 호출 실패, sample은 DB 연습용 상태입니다.

Part 05는 같은 유형·status=answered·helpful=true 기록을 최근 최대 두 건 읽습니다. 별도 테이블이나 파일 적재는 필요하지 않습니다.

## 자동 생성 ID

learning_notes의 id는 DB의 gen_random_uuid(), created_at은 now()로 채웁니다. Python에서는 title·content만 보냅니다. ktai_chat_logs의 id는 Python의 uuid4()로 먼저 만들어 저장 재시도에 사용합니다.

조회·수정·삭제·피드백에는 실제 반환 ID를 사용합니다. 같은 상담 ID로 저장을 재시도해도 기존 행과 선택 상태를 덮어쓰지 않습니다.

## 실제 데이터 확인

schema.sql 실행 후 check_setup.sql을 블록별로 실행합니다. 처음에는 행이 0개여도 정상입니다. Python으로 생성한 행의 ID를 Table Editor에서 찾습니다.

few-shot 관찰 파일은 outputs에 공통 지시·요청·실제 사용 예시·응답을 보관합니다. API 키는 저장하지 않습니다.
