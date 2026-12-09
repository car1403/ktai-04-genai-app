# 반복문으로 예시·질문 구성 · 3시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`prompt_demo.py`에서 실제 프롬프트를 출력하고 `few_shot.py`의 반복문과 문자열 구성을 수정합니다.

## 실행 파일

- [db.py](db.py)
- [llm.py](llm.py)
- [few_shot.py](few_shot.py)
- [prompt_demo.py](prompt_demo.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

Supabase는 [상세 설정](../../part-02/04-supabase-setup/SUPABASE-SETUP.md)을 완료합니다. learning_notes 테이블은 04단원에서 생성합니다.

실제 모델을 사용하는 파일의 provider는 openai·gemini·qwen·kt 중 자신의 연결로 맞춥니다. 키·모델 ID는 이전 LLM·프롬프트 과정에서 준비한 설정을 사용합니다.

상담 테이블은 [11단원 SQL](../../part-04/11-answer-and-save/sql/02-chat-logs.sql)을 Supabase SQL Editor에서 실행해 준비합니다. 12단원부터는 11단원에서 저장한 기록을 함께 사용합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-05\14-build-few-shot
..\..\.venv\Scripts\python.exe prompt_demo.py
```

macOS:

```bash
cd part-05/14-build-few-shot
../../.venv/bin/python prompt_demo.py
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 이 챕터는 FastAPI 서버를 켜지 않습니다. Python 프로그램은 실행 후 종료됩니다.

프롬프트 안에 과거 질문·자료·답변과 현재 질문이 구분되어 출력되고 실제 모델 답변이 나옵니다. provider와 category를 자신의 설정에 맞춥니다. 예시 0건이어도 현재 질문으로 호출합니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `load_examples` | DB에서 선택된 과거 대화를 가져옵니다. |
| `format_examples·build_prompt` | 반복문과 join으로 과거 예제와 현재 질문을 구분해 붙입니다. |
| `ask_llm` | 완성한 문자열을 실제 모델에 전달합니다. |

반복문으로 과거 질문·자료·답변을 모은 뒤 join으로 연결합니다. 현재 질문은 별도 영역에 붙입니다. 예시가 없으면 현재 질문만 구성합니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

예시 앞에 예시 1·예시 2 번호를 넣도록 format_examples를 수정하세요. 반복문과 카운터를 직접 작성합니다.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../13-load-examples/README.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../15-integrated-app/README.md)
