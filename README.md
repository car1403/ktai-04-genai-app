# 04 · FastAPI·Supabase·LLM 앱 만들기 · 47시간

**작은 프로그램 실행 → 코드 수정·응용 → my-app 통합 복습 → 프로젝트** 순서로 배웁니다.

처음 시작한다면 [환경 설치](SETUP.md) 후 [첫 서버 실습](part-01/01-create-server/README.md)으로 갑니다. [전체 실습과 파일 목록](COURSE-DETAILS.md)에서 현재 위치를 찾을 수 있습니다.

## 학습 순서

| Part | 시간 | 배울 내용 | 마친 뒤 직접 작성 |
|---|---|---|---|
| [01 · FastAPI](part-01/README.md) | 7시간 | 첫 서버·단일 CRUD·메모리 메모·첫 배포 | [내 메모 API 복습](part-01/REVIEW.md) → [Render 첫 배포](part-01/03a-render-deploy/README.md) |
| [02 · Supabase](part-02/README.md) | 8시간 | DB 준비·Python CRUD·함수 | [내 DB 처리 파일](part-02/REVIEW.md) |
| [03 · API와 DB](part-03/README.md) | 6시간 | API·DB 통합·입력과 오류 처리 | [내 API와 DB 연결](part-03/REVIEW.md) |
| [04 · 실제 LLM](part-04/README.md) | 10시간 | 모델 호출·대화 저장·조회·예제 선택 | [내 상담 API](part-04/REVIEW.md) |
| [05 · DB Few-shot](part-05/README.md) | 10시간 | 선택 예제 조회·프롬프트·API 통합 | [내 Few-shot 기능](part-05/REVIEW.md) |
| [06 · 웹 화면](part-06/README.md) | 6시간 | 화면 이동·CRUD·질문·기록 화면 | [내 웹 화면 연결](part-06/REVIEW.md) |

총 6개 Part·20개 실습·47시간입니다. 01~19 실습 사이에 Part 01 마무리 배포 폴더 03a-render-deploy가 추가되어 있습니다. 각 시간에는 실행·응용·통합 복습을 포함합니다.

## 어떤 폴더에서 작업하나요?

| 위치 | 사용하는 방법 |
|---|---|
| 각 part의 챕터 폴더 | 준비된 작은 프로그램을 실행하고 직접 수정 |
| [my-app](my-app/README.md) | Part별로 배운 기능을 직접 합치는 복습 프로젝트. Python 파일은 주석 틀로 시작 |
| [reference](reference/README.md) | 작성 중 막힌 함수와 연결을 비교하는 완성 참고 코드 |

챕터의 README에서 설명·실행 방법을 읽고, PRACTICE.md로 응용하고, 챕터 REVIEW.md에 실행 결과를 정리합니다. Part 바로 아래 REVIEW.md는 my-app에 합치는 복습입니다. 두 REVIEW의 역할을 구분합니다.

Python 파일은 각 챕터에서 독립 실행합니다. DB 테이블·실습 데이터·모델 설정은 같은 환경을 이어 사용합니다. 서버를 바꿀 때는 이전 서버를 Ctrl+C로 종료합니다.

## 필요한 설명 찾아보기

| 필요한 내용 | 안내 |
|---|---|
| 설치·실행·온라인 실습 순서 | [SETUP](SETUP.md) · [온라인 실습](ONLINE-CLASS.md) |
| 코드 용어·API 주소·모델 | [용어](CONCEPTS.md) · [API와 모델](API-MODELS.md) |
| DB·SQL이 처음일 때 | [처음부터 DB 준비](DATABASE-SETUP.md) · [Supabase 로그인·URL·키](part-02/04-supabase-setup/SUPABASE-SETUP.md) |
| 테이블 SQL 위치 | [DB 생성 자료](data/README.md) |
| Render 배포 | [첫 배포 순서](RENDER-DEPLOY.md) · [my-app 배포](my-app/RENDER-DEPLOY.md) · [참고 코드 배포](reference/RENDER-DEPLOY.md) |
| 화면과 서버 연결 | [웹 기초](part-06/WEB-BASICS.md) · [오류 확인 실습](part-06/DEBUG-PRACTICE.md) |
| 응용·직접 작성 | [응용 목차](CHALLENGES.md) · [my-app 통합 응용](my-app/PROJECT-PRACTICE.md) |
| AI 도움을 받아 코딩 | [코드 읽기·수정](ai-coding-guide.md) · [코딩 도구 활용](ai-coding/github-copilot-vscode.md) |

실제 모델은 이전 LLM·프롬프트 과정에서 연결한 제공사를 이어 사용합니다. 이 과정의 01~03번 FastAPI 챕터와는 구분합니다.

## 수업 이후 한 달 프로젝트

[프로젝트 시작](PROJECT-GUIDE.md) → [기획·분석·설계·개발·산출물](project-templates/README.md) 순서로 진행합니다. [VS Code Git 협업](project-templates/GIT-TEAM-WORKFLOW.md)과 [Codex 화면 개발](project-templates/CODEX-UI-GUIDE.md)을 함께 사용합니다.

## 추가 자료

- [날짜·문자열 변환·날짜 기반 키 실습](date_test/README.md)
- [이전·다음 과정과의 연결](COURSE-CONNECTION.md)
- [기존 단일 화면 미리보기 안내](web/README.md): 화면을 나눠 배우는 기본 실습은 Part 06입니다.
