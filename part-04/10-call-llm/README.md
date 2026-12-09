# 실제 모델 호출 함수 직접 작성 · 3시간

[Part 목차](../README.md) · [응용 과제](PRACTICE.md) · [Part 통합 복습](../REVIEW.md)

## 이번에 배울 것

이 폴더의 작은 프로그램을 실행하고 코드를 수정합니다. 앞 챕터의 Python 파일을 복사할 필요는 없습니다. `my-app`에 합치는 작업은 Part 마지막에 합니다.

`llm_demo.py`에서 질문과 제공사를 바꾸고 `llm.py`의 실제 SDK 호출을 따라갑니다.

## 실행 파일

- [llm.py](llm.py)
- [llm_demo.py](llm_demo.py)

## 준비

[과정 환경 설정](../../SETUP.md)을 먼저 진행합니다. .venv와 .env는 과정 최상위에 하나씩 둡니다.

이번 챕터는 모델만 직접 호출하므로 Supabase 연결과 FastAPI 서버가 필요하지 않습니다.

실제 모델을 사용하는 파일의 provider는 openai·gemini·qwen·kt 중 자신의 연결로 맞춥니다. 키·모델 ID는 이전 LLM·프롬프트 과정에서 준비한 설정을 사용합니다.

## 실행하기

기존 서버가 있으면 Ctrl+C로 종료합니다. 과정 최상위에서 **새 Terminal**을 열고 아래를 실행합니다.

Windows PowerShell:

```powershell
cd part-04\10-call-llm
..\..\.venv\Scripts\python.exe llm_demo.py
```

macOS:

```bash
cd part-04/10-call-llm
../../.venv/bin/python llm_demo.py
```

이미 이 챕터 폴더에 있다면 cd는 생략합니다. 이 챕터는 FastAPI 서버를 켜지 않습니다. Python 프로그램은 실행 후 종료됩니다.

모델명과 실제 답변이 출력됩니다. 먼저 `llm_demo.py`의 provider를 자신의 제공사로 맞춥니다. 재실행할 때마다 실제 모델 요청이 발생합니다.

## 코드 이해하기

| 읽을 위치 | 역할 |
|---|---|
| `llm_demo.py` | 질문과 provider를 정합니다. |
| `ask_llm` | 자신의 제공사 분기를 읽고 실제 요청의 model과 prompt를 찾습니다. |
| `answer` | SDK 응답에서 본문을 꺼내 출력합니다. |

직접 SDK 클라이언트를 만들고 요청 인자에 모델 ID와 prompt를 넣습니다. 응답에서 answer를 꺼내 모델명과 함께 반환합니다. 이 함수 안에는 DB 작업을 넣지 않습니다.

실행 파일에서 시작해 호출되는 함수로 이동하며 읽습니다. 이번 개념을 담은 함수 하나를 직접 다시 작성한 뒤 같은 결과가 나오는지 실행합니다.

## 직접 바꾸기

질문을 input으로 받고 ask_llm으로 전달하는 llm_demo.py를 작성하세요. SDK 응답에서 모델 ID와 텍스트를 출력하세요.

원본을 한 번 실행한 다음 코드를 바꾸고 다시 실행합니다. [응용 과제](PRACTICE.md)에 바꿀 위치와 완료 조건이 있습니다. Part 마지막에는 [my-app 복습](../REVIEW.md)으로 연결합니다.

## 학습 이동

[이전 단계](../../part-03/REVIEW.md) · [챕터 실행 기록](REVIEW.md) · [다음 실습 또는 Part 통합 복습](../11-answer-and-save/README.md)
