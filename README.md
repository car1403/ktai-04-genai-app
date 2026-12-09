# 04 · FastAPI·Supabase·LLM 앱 만들기 · 40시간

**챕터의 작은 프로그램 실행 → 코드 수정과 응용 → Part별 my-app 통합 복습**으로 배웁니다.

[설치·실행](SETUP.md) · [전체 파일과 학습 순서](COURSE-DETAILS.md) · [온라인 실습 안내](ONLINE-CLASS.md) · [my-app 복습](my-app/README.md)

| Part | 시간 | 챕터 실습 | 통합 복습 |
|---|---|---|---|
| [01](part-01/README.md) | 6시간 | 첫 서버·단일 CRUD·메모리 메모 CRUD | 내 메모 API |
| [02](part-02/README.md) | 8시간 | Supabase 설정·Python CRUD·함수 | 내 DB 처리 파일 |
| [03](part-03/README.md) | 6시간 | DB 메모 API·검증·오류 | 내 API와 DB 연결 |
| [04](part-04/README.md) | 10시간 | 실제 모델·질문 API·대화 저장·선택 | 내 상담 API |
| [05](part-05/README.md) | 10시간 | DB 예제 조회·프롬프트·통합 실행 | 내 Few-shot 앱 |

5개 Part·15개 챕터·총 40시간이며, 각 시간에 실행·수정·응용·통합 복습을 포함합니다. DB는 Supabase를 사용합니다.

## 어디서 코딩하나요?

각 챕터 폴더에는 바로 실행할 app.py 또는 작은 Python 프로그램이 있습니다. README의 명령으로 먼저 실행한 뒤 코드를 직접 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. DB 테이블·실습 데이터·모델 설정은 이어서 사용합니다.

Part를 마치면 REVIEW.md를 따라 my-app에 배운 기능을 직접 작성합니다. my-app은 별도의 복습 프로젝트이며 처음부터 완성되어 있지 않습니다. [reference](reference/README.md)는 통합이 막힐 때 비교할 자료입니다.

## 처음 시작하기

1. [SETUP.md](SETUP.md)에서 .venv와 .env를 준비합니다.
2. [첫 서버 챕터](part-01/01-create-server/README.md)의 app.py를 실행합니다.
3. 코드를 읽고 수정한 뒤 PRACTICE.md의 작은 기능을 추가합니다.
4. Part 마지막에 REVIEW.md로 my-app을 복습합니다.

[Supabase 상세 설정](part-02/04-supabase-setup/SUPABASE-SETUP.md)은 로그인·프로젝트·URL·키·SQL·연결을 차례로 설명합니다. 실제 모델은 01~03에서 연결한 제공사를 이어 사용합니다.
