# 실습 · 실제 대화 저장

[단원 설명](../../07-prompt-and-storage/README.md) · [실습 목록](../README.md)

## 준비와 실행

Supabase 두 테이블·키와 실제 모델 설정을 확인하고 서버를 켭니다.

practice.py는 실제 모델 요청 1건, 상담 저장, 최근 기록 조회를 실행합니다. 다시 실행하면 새 모델 요청·새 상담 ID가 생깁니다.

## 직접 해 보기

1. provider·question을 맞추고 실행합니다.
2. record.id·answer·saved·storage_error를 확인합니다.
3. GET 목록과 Table Editor에서 같은 ID를 찾습니다.
4. 서버만 재시작하고 GET 목록을 다시 실행해 기록이 남는지 확인합니다.
5. 질문을 바꿔 다시 실행하고 새 ID와 저장된 질문을 확인합니다. 이 단계는 추가 모델 요청 1건입니다.

## 결과 확인

모델 답변 성공과 저장 성공을 나눠 봅니다. 저장만 실패하면 받은 record만 POST /api/logs로 보내는 방법을 설명합니다.

[review.md](review.md)에 아래 항목을 적습니다. 실패했다면 예상·실제 결과·고친 점을 함께 기록합니다.

<details>
<summary>시도한 뒤 답안 보기</summary>

[solution.py](solution.py)를 읽어 본인 코드와 비교합니다. 실행하면 코드에 적힌 실제 작업이 반복됩니다. 모델 단원은 요청이 다시 발생하며, 화면 안내 파일만 실행하는 단원은 브라우저에서 동작을 확인합니다.

</details>


[다음 단원](../../08-browser-ui/README.md)
