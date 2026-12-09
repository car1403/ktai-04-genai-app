# 직접 만들기: 서버 값이 화면까지 오게 하기

[챕터로 돌아가기](README.md) · [통합 응용](../../my-app/PROJECT-PRACTICE.md)

## 목표

서버가 계산한 답변 글자 수를 화면에 표시하고 대화의 저장 시각을 목록에 표시합니다.

| 파일 | 바꿀 곳 |
|---|---|
| app.py | answer_question의 최상위 응답에 answer_length 추가 |
| web/chat.html | 글자 수 결과 영역 추가 |
| web/chat.js | 응답의 answer_length 표시, 새 요청·실패 시 초기화 |
| web/history.js | record.created_at을 읽어 저장 시각 표시 |

1. app.py에서 len(result["answer"])를 계산합니다. 기존 record·saved·storage_error는 유지합니다.
2. Swagger에서 실제 모델 요청을 한 번 보내 응답 필드가 추가됐는지 확인합니다.
3. chat.js에서 받은 값을 결과 영역에 표시합니다. 브라우저에서 따로 계산하는 대신 서버 값을 사용합니다.
4. 기록 화면은 모델을 호출하지 않고 기존 created_at을 읽어 표시합니다. 시각 문자열은 우선 그대로 표시해도 됩니다.

완료 조건:

- [ ] Swagger 응답과 화면의 글자 수가 같음
- [ ] 새 질문을 보내거나 실패했을 때 이전 글자 수가 남지 않음
- [ ] DB 저장만 실패하면 이미 받은 답변과 글자 수는 유지됨
- [ ] 기록 화면에 기존 대화의 저장 시각이 표시됨

프로젝트 연결: 현재 자료가 어디서 오는지 정하고, 입력창 → request.evidence → 프롬프트로 전달되는 위치를 설명합니다. DB 데이터를 쓰려면 별도 조회 후 넣는 코드가 필요합니다.
