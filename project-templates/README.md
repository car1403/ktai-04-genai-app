# 한 달 프로젝트 진행 순서와 산출물

[전체 교재](../README.md) · [프로젝트 시작 안내](../PROJECT-GUIDE.md)

**기획 → 요구사항 분석 → 화면·DB·API 설계 → 개발 → 실행 확인 → 결과 정리·발표** 순서로 진행합니다. 각 문서는 처음부터 길게 쓰기보다 다음 작업에 필요한 내용을 먼저 채우고 실제 코드에 맞춰 갱신합니다.

## 무엇부터 작성하나요?

| 순서 | 할 일 | 작성할 문서·결과물 | 다음 단계로 갈 조건 |
|---|---|---|---|
| 1. 기획 | 사용자·문제·핵심 기능·범위 정하기 | [PLAN.md](PLAN.md) | 만들 기능과 한 달 범위가 정해짐 |
| 2. 분석 | 기능별 입력·처리·결과·예외 정리 | [REQUIREMENTS.md](REQUIREMENTS.md) | 각 기능을 실행해 확인할 방법이 있음 |
| 3. 설계 | 화면 이동·DB 열·API·LLM 입력 결정 | [DESIGN.md](DESIGN.md) | 어떤 버튼이 어떤 API·데이터를 쓰는지 연결됨 |
| 4. 개발 | DB·API·LLM 구현, Codex로 화면 만들고 연결 | [Codex 화면 개발 안내](CODEX-UI-GUIDE.md), 소스 코드·SQL | 핵심 기능이 화면에서 끝까지 실행됨 |
| 5. 확인 | 정상·빈 값·잘못된 입력·연결 실패 확인 | [VERIFICATION.md](VERIFICATION.md) | 확인 결과와 남은 문제가 기록됨 |
| 6. 정리 | 새 환경 실행·산출물 정리·발표 준비 | [실행 README](README-TEMPLATE.md), [FINAL-REPORT.md](FINAL-REPORT.md) | 다른 사람이 실행 방법과 결과를 이해함 |

[WORKFLOW.md](WORKFLOW.md)에서 단계별 작업을 자세히 봅니다. 매주 [PROGRESS.md](PROGRESS.md)에 진행 상황과 다음 작업을 남깁니다.

## VS Code로 Git 팀 작업하기

[화면으로 하는 협업 안내](GIT-TEAM-WORKFLOW.md)에서 개인 브랜치 → 변경 확인·Commit·Push → 팀장 병합 → main 받기를 배웁니다. [처음 준비](GIT-SETUP-VSCODE.md)와 [로컬 화면 연습](GIT-PRACTICE.md)을 사용합니다. PR을 남길 팀은 [VS Code PR 확장 절차](PULL-REQUEST.md)로 병합합니다.

## 네 주에 배치하기

| 기간 | 중심 작업 | 남길 결과 |
|---|---|---|
| 1주차 | 기획·분석·설계 | 계획서·요구사항·화면/DB/API 설계 |
| 2주차 | DB·API·실제 LLM 개발 | Swagger로 실행 가능한 핵심 서버 |
| 3주차 | Codex 화면 개발·API 연결 | 메뉴·CRUD·질문·기록 화면 |
| 4주차 | 실행 확인·수정·문서·발표 | 확인 기록·실행 README·최종 보고서 |

## 프로젝트에 문서 배치하기

여기는 작성 양식과 안내입니다. 자신의 프로젝트에 필요한 양식을 복사한 뒤 실제 내용으로 채웁니다. 기본 배치는 다음과 같습니다.

```text
my-project/
├── README.md               # README-TEMPLATE.md로 작성한 실제 실행 안내
├── requirements.txt
├── .env.example            # 빈 설정 양식
├── .gitignore
├── app.py                  # 자신의 실제 코드 구조에 따라 정리
├── db.py
├── llm.py
├── web/                    # HTML·CSS·JavaScript
├── sql/                    # 생성·변경 SQL
└── docs/
    ├── PLAN.md
    ├── REQUIREMENTS.md
    ├── DESIGN.md
    ├── PROGRESS.md
    ├── VERIFICATION.md
    ├── FINAL-REPORT.md
    └── screenshots/         # 실제 실행 화면
```

양식을 복사한 뒤 링크와 파일 경로를 자신의 구조에 맞춥니다. 04의 .gitignore는 최상위 /PLAN.md를 제외하므로 계획서는 위처럼 docs/PLAN.md에 둡니다.

## 마지막에 필요한 산출물

| 산출물 | 포함할 내용 |
|---|---|
| 기획서 | 사용자·문제·목표·기본 기능·일정·담당 |
| 요구사항 | 기능별 입력·처리·출력·예외·완료 조건 |
| 설계서 | 화면 구성·이동·DB·API·LLM 데이터 흐름 |
| 실행 소스 묶음 | Python·web·requirements·.env.example·.gitignore·SQL |
| 실행 확인 기록 | 실제 입력·기대 결과·실제 결과·수정·미해결 사항 |
| 실행 README | 설치·키 준비·SQL·첫 데이터·서버 실행·사용 순서 |
| 최종 보고서·시연 자료 | 구현 결과·화면 캡처·역할·문제 해결·남은 작업 |

소스는 Git 저장소 또는 같은 구조의 파일 묶음으로 정리합니다. 발표는 최종 보고서와 실제 시연을 중심으로 준비하고, 별도 PPT·PDF는 필요한 경우 추가합니다. [제출 확인](DELIVERABLES.md)에서 빠진 항목을 확인합니다.
