# 질문 받기와 입력 검사 · 3시간

[파트 목차](../README.md) · [연결 랩](../labs/02-question-input/README.md)

## 준비와 목표

04 서버를 켭니다. 이 단원은 DB·LLM을 사용하지 않습니다. 질문을 JSON으로 보내고 잘못된 입력이 함수 실행 전에 거부되는지 확인합니다.

POST는 요청 본문(body)에 자료를 담아 보냅니다. `/api/echo`는 받은 질문을 정리해 그대로 돌려주는 연습 주소입니다.

## 1. Swagger로 정상 질문 보내기

1. http://127.0.0.1:8000/docs 를 엽니다.
2. **Part 01 · 서버와 입력 검사 → POST /api/echo**를 펼칩니다.
3. Try it out을 누르고 Request body를 아래 내용으로 바꿉니다.

```json
{"question": "  요금 문의입니다.  ", "category": "요금"}
```

4. Execute를 누릅니다. 정상 응답은 200입니다.

```json
{"question": "요금 문의입니다.", "category": "요금"}
```

question은 질문 문장, category는 요금·배송·계정 중 하나입니다. 앞뒤 공백이 제거됩니다. JSON은 필드 이름과 문자열을 큰따옴표로 적고 항목 사이를 쉼표로 구분합니다.

## 2. 입력 검사를 이해하기

[common/schemas.py](../../common/schemas.py)의 EchoInput이 검사합니다. Pydantic은 입력 필드와 형식을 확인하는 도구입니다.

| 항목 | 조건 |
|---|---|
| question | 필수 문자열, 1~500자. 공백만 있으면 안 됨 |
| category | 생략하면 요금. 입력하면 요금·배송·계정 중 하나 |
| 그 밖의 필드 | 허용하지 않음 |

형식이 맞으면 [app.py](../../app.py)의 echo 함수가 실행됩니다. 틀리면 422 응답이 먼저 반환됩니다. 모델 설정은 뒤 파트의 QuestionInput에서 추가하므로 여기서는 question·category만 사용합니다.

## 3. 일부러 잘못 보내 보기

| Request body에서 바꿀 것 | 예상 결과 |
|---|---|
| question을 빈 문자열 또는 공백만 입력 | 422 |
| question을 빼고 category만 보냄 | 422 |
| category를 결제로 입력 | 422 |
| question 이름을 message로 변경 | 422: question 누락·허용되지 않은 필드 |
| category만 빼고 정상 question 전송 | 200, category는 요금 |

422의 detail에서 `loc`는 문제가 난 위치, `msg`는 이유입니다. 예를 들어 loc에 body·question이 있으면 요청 본문의 question부터 고칩니다.

## 4. Python 실습

[example.py](example.py)를 04 가상환경으로 실행합니다. question을 수정해 정상 응답을 확인한 뒤 [연결 랩](../labs/02-question-input/README.md)에서 공백·길이·필드 이름을 바꿉니다.

코드에서는 Python 딕셔너리를 작성하고 공통 요청 함수가 JSON으로 바꿉니다. 연결 오류는 서버를, 422는 입력값을 확인합니다. 다음 Part 02에서는 같은 입력 검사 방식으로 DB 메모를 다룹니다.
