# 실습 · 서버와 임시 메모

[단원 설명](../../01-first-api/README.md) · [실습 목록](../README.md)

## 준비와 실행

04 서버를 켭니다. Supabase·LLM 설정은 필요하지 않습니다.

practice.py는 GET /health만 요청합니다. 메모 실습은 단원에 연결된 memory-crud.py 또는 Swagger를 사용합니다. 모델 요청은 없습니다.

## 직접 해 보기

1. practice.py를 실행해 200과 status=ok를 확인합니다.
2. Swagger의 /practice/notes에서 서로 다른 메모 두 개를 POST합니다.
3. 첫 번째 ID에 PUT으로 제목·내용을 바꾸고, 두 ID를 GET해 첫 번째만 바뀌었는지 봅니다.
4. 빈 제목을 보내 422를 확인합니다.
5. 서버를 종료·재시작한 뒤 목록 []와 이전 ID의 404를 확인합니다.

## 결과 확인

POST는 201, GET·PUT은 200입니다. 수정은 ID와 메모 개수를 유지합니다. 재시작하면 메모가 사라지는 이유를 설명할 수 있어야 합니다.

[review.md](review.md)에 아래 항목을 적습니다. 실패했다면 예상·실제 결과·고친 점을 함께 기록합니다.

<details>
<summary>시도한 뒤 답안 보기</summary>

[solution.py](solution.py)를 읽어 본인 코드와 비교합니다. 실행하면 코드에 적힌 실제 작업이 반복됩니다. 모델 단원은 요청이 다시 발생하며, 화면 안내 파일만 실행하는 단원은 브라우저에서 동작을 확인합니다.

</details>


[다음 단원](../../../part-01/02-question-input/README.md)
