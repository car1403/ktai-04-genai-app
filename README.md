# 04 · FastAPI와 Supabase AI 상담 앱 · 40시간

**FastAPI 기초 → Python·DB CRUD → FastAPI·DB 통합 → FastAPI·LLM → DB few-shot** 순서로 상담 앱을 완성합니다. 앞 과정의 Python·프롬프트·모델 연결을 활용합니다.

[환경 준비](SETUP.md) · [혼자 따라가는 학습 순서](COURSE-DETAILS.md) · [실습 기록·제출](ONLINE-CLASS.md) · [데이터](data/README.md) · [이전·다음 과정 연결](COURSE-CONNECTION.md)

| 파트 | 시간 | 핵심 내용 | 완료 결과 |
|---|---|---|---|
| [Part 01 · FastAPI 기초](part-01/README.md) | 6시간 | Swagger·임시 메모 CRUD·입력 검사 | DB 없이 API 요청·응답 이해 |
| [Part 02 · DB 직접 연결](part-02/README.md) | 8시간 | Supabase 상세 설정·Python SDK CRUD | 간단한 Python 프로그램으로 DB 처리 |
| [Part 03 · FastAPI·DB 통합](part-03/README.md) | 6시간 | 같은 DB CRUD를 API로 제공 | Swagger·HTTP 요청으로 DB 처리 |
| [Part 04 · FastAPI·LLM](part-04/README.md) | 10시간 | 실제 모델·질문/답변 저장·웹·피드백 | 실제 상담 생성·저장·조회 |
| [Part 05 · DB few-shot](part-05/README.md) | 10시간 | 선택한 과거 상담 조회·예시 적용·비교 | 예시 조회·포함 여부와 실제 응답 확인 |

총 40시간, 5파트, 12단원입니다. 설명·따라 하기·직접 수정·설정 및 오류 해결을 포함한 실습 시간입니다. DB 직접 연결과 FastAPI·DB 통합을 다른 파트에서 차례로 연습합니다.

## 처음부터 따라가기

1. [SETUP](SETUP.md)에서 Python 환경과 서버 실행 방법을 준비합니다.
2. Part 01은 키 없이 /practice/notes와 /api/echo로 요청·응답을 연습합니다.
3. Part 02에서 Supabase 가입·프로젝트·키·테이블을 준비하고 Python으로 직접 CRUD를 실행합니다. 서버는 없어도 됩니다.
4. Part 03에서 서버를 켜고 /notes로 같은 DB의 CRUD를 실행합니다.
5. Part 04에서 실제 모델 설정 후 /api/answer를 연결합니다. save=true로 질문·답변을 저장하고 예시로 사용할 기록을 선택합니다.
6. Part 05에서 few_shot=true로 DB의 선택한 상담을 예시로 가져와 실제 응답을 비교합니다.

각 단원의 example.py → 실습 practice.py → 기록 review.md → solution.py 순서로 진행합니다. 서버는 04 폴더의 app.py 하나입니다. 모델 응답, DB 저장, 예시 포함 여부를 각각 확인합니다.

## 주요 파일

| 위치 | 역할 |
|---|---|
| [app.py](app.py) | FastAPI 주소·입력 연결 |
| [common/memory_notes.py](common/memory_notes.py) | Part 01 임시 메모 저장 |
| [common/schemas.py](common/schemas.py) | 요청·기록 형식 검사 |
| [common/notes.py](common/notes.py) | Part 02 Supabase 메모 CRUD |
| [common/storage.py](common/storage.py) | 대화 기록 저장·조회·피드백 |
| [common/providers.py](common/providers.py) | 실제 모델 연결 |
| [common/service.py](common/service.py) | 자료·프롬프트·LLM·저장 흐름 |
| [common/few_shot.py](common/few_shot.py) | DB에서 같은 유형의 선택한 상담을 최대 두 건 선택 |
| [data/check_few_shot.sql](data/check_few_shot.sql) | 선택한 상담 예시 조회 조건 확인 |
| [web/index.html](web/index.html) | 상담·기록·피드백·few-shot 선택 화면 |

대화 저장은 질문과 답변 한 쌍을 한 행으로 보관하는 범위입니다. Part 05에서는 선택한 과거 상담을 답변 방법의 예시로 가져옵니다. 같은 사용자의 여러 차례 대화를 묶어 맥락을 유지하는 기능은 [선택 확장](CHALLENGES.md)입니다. pgvector 문서 검색은 05에서 배웁니다.

서버용 키는 .env에 두고 웹 코드·Git 저장소에 넣지 않습니다. 실제 모델 요청에는 비용·사용량이 반영됩니다. 저장만 실패하면 같은 기록 저장 재시도로 모델 재호출을 줄입니다.
