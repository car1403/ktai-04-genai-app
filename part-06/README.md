# Part 06 · 웹 화면과 서버 연결 · 6시간

[전체 목차](../README.md) · [웹 기초 설명](WEB-BASICS.md) · [오류 확인 실습](DEBUG-PRACTICE.md) · [my-app 통합 복습](REVIEW.md)

Part 01~05의 서버를 화면에서 사용합니다. HTML·CSS의 기본 틀을 제공하고, 화면 이동·버튼 클릭·입력값·API 요청·결과 표시를 직접 수정합니다. 아래 시간에는 실행·응용·my-app 복습을 포함합니다.

| 챕터 | 시간 |
|---|---|
| [16 · 화면 이동과 서버 상태 확인](16-page-navigation/README.md) | 1시간 |
| [17 · 메모 CRUD 화면 만들기](17-notes-screen/README.md) | 2시간 |
| [18 · 실제 LLM 질문과 대화 기록 화면](18-llm-screen/README.md) | 1.5시간 |
| [19 · 화면 통합과 DB Few-shot 연결](19-history-and-few-shot/README.md) | 1.5시간 |

16단원은 DB·LLM 없이 시작합니다. 17단원부터는 기존 Supabase 설정을 사용하고, 18~19단원은 실제 모델을 호출합니다. HTML·CSS·JavaScript 패키지를 따로 설치하지 않습니다.

각 챕터 app.py를 실행한 뒤 http://127.0.0.1:8000 에 접속합니다. 챕터를 바꿀 때 이전 서버를 종료합니다. 메모·대화는 같은 DB를 사용하고 폼에 아직 저장하지 않은 값은 화면 이동 시 사라집니다.

## 이 Part의 진행 순서

[06 Part 첫 실습](16-page-navigation/README.md) → 각 챕터 실행·응용·기록 → [my-app 통합 복습](REVIEW.md)
