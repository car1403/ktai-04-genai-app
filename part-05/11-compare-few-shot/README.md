# 예시 없는 요청과 포함한 요청 관찰 · 3시간

[파트 목차](../README.md) · [실습](../labs/11-compare-few-shot/README.md)

## 준비

같은 문의 유형의 응답 성공 기록을 최소 한 건 선택합니다. 서버·DB·모델을 준비합니다. 질문·자료·모델·공통 규칙을 그대로 두고 few_shot만 false와 true로 바꿉니다.

## 실행

1. [example.py](example.py)의 provider를 맞춥니다.
2. 04 가상환경으로 실행합니다. 사전 조회에서 예시가 없거나 조회에 실패하면 모델 호출 전에 종료합니다.
3. 첫 번째는 예시 없이, 두 번째는 DB 예시를 넣어 요청합니다. **실제 모델 요청은 총 2건**입니다.
4. 안내된 outputs/few-shot-compare-….json을 엽니다.

두 응답은 화면에 나란히 관찰하고 보관합니다. 실행 중에는 기록 선택 상태나 공통 규칙을 바꾸지 않습니다. save=false이므로 새 답변은 DB에 저장하지 않지만 예시 조회에는 DB 연결이 필요합니다.

## 파일에서 확인

| 항목 | 확인할 내용 |
|---|---|
| results[0].request.few_shot | false |
| results[1].request.few_shot | true |
| response.record.status·answer | 두 실제 모델 요청의 성공 여부·반환 문자열 |
| response.few_shot.used_count | 두 번째 요청에 포함한 예시 수 |
| selected_examples | 실제 사용한 과거 기록 |
| comparison_ready | 두 요청 성공과 예시 사용을 모두 확인했는지 |

comparison_ready는 실행 조건을 확인하는 값입니다. false이면 모델 요청 결과와 예시 수를 확인합니다. 사전 조회 뒤 DB가 바뀔 수도 있어 파일에는 실제 모델 요청에 사용한 응답의 예시를 보관합니다.

## 직접 바꿔 보기

POST /api/feedback으로 다른 기록을 선택하거나 해제합니다. GET /api/examples에서 ID가 달라졌는지 보고 다시 실행합니다. 추가 실행도 모델 요청 두 건입니다.

예시가 없으면 API는 기본 프롬프트로 답할 수 있지만, 이 관찰 파일을 만들기 전에는 예시를 한 건 이상 준비합니다. 다음 [통합 실행 실습](../12-integrated-demo/README.md)에서 전체 흐름을 연결합니다.
