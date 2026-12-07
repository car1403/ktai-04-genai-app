# 실습 · FastAPI DB CRUD

[단원 설명](../../05-api-and-db/README.md) · [실습 목록](../README.md)

## 준비와 실행

Supabase 설정을 유지하고 04 서버를 켭니다.

practice.py는 HTTP로 메모 생성·조회·수정·삭제를 하고 마지막 GET의 404까지 확인합니다. 모델 요청은 없습니다.

## 직접 해 보기

1. practice.py의 제목·내용을 바꾸고 실행합니다.
2. 생성 201, 상세·수정 200, 삭제 후 상세 404를 구분합니다.
3. Swagger에서 POST /notes만 실행해 메모를 남기고 Table Editor에서 찾습니다.
4. 같은 ID를 PUT으로 수정하고 GET으로 확인합니다.
5. 본인이 만든 메모만 DELETE하고 404를 확인합니다.

## 결과 확인

최종 404는 삭제 확인 결과입니다. 503이 나오면 Supabase 설정을 확인합니다. 임시 메모 /practice/notes와 DB 메모 /notes를 구분합니다.

[review.md](review.md)에 아래 항목을 적습니다. 실패했다면 예상·실제 결과·고친 점을 함께 기록합니다.

<details>
<summary>시도한 뒤 답안 보기</summary>

[solution.py](solution.py)를 읽어 본인 코드와 비교합니다. 실행하면 코드에 적힌 실제 작업이 반복됩니다. 모델 단원은 요청이 다시 발생하며, 화면 안내 파일만 실행하는 단원은 브라우저에서 동작을 확인합니다.

</details>


[다음 단원](../../../part-04/06-real-llm/README.md)
