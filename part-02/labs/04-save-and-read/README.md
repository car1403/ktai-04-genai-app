# 실습 · Python DB CRUD

[단원 설명](../../04-save-and-read/README.md) · [실습 목록](../README.md)

## 준비와 실행

Supabase 테이블·.env·04 .venv가 필요합니다. FastAPI 서버는 켜지 않아도 됩니다.

practice.py는 새 메모를 생성하고 목록·상세·수정·삭제를 이어 실행합니다. 마지막에는 방금 만든 메모를 삭제합니다. 모델 요청은 없습니다.

## 직접 해 보기

1. practice.py의 title·content를 본인 문장으로 바꿉니다.
2. 실행 후 C·R·U·D 출력과 같은 ID가 이어지는지 확인합니다.
3. 단원의 01-create-note.py만 별도로 실행해 남아 있는 행을 Table Editor에서 찾습니다.
4. 03·04·05 개별 파일은 각자 새 연습 메모를 만든다는 점을 코드에서 확인합니다.
5. 수정·삭제의 eq("id", note_id)가 어떤 행을 고르는지 설명합니다.

## 결과 확인

DB 직접 실습이므로 HTTP 상태는 없습니다. 반환 행의 내용과 ID를 비교합니다. 전체 예제 후 메모가 남지 않는 것은 마지막 삭제 때문입니다.

[review.md](review.md)에 아래 항목을 적습니다. 실패했다면 예상·실제 결과·고친 점을 함께 기록합니다.

<details>
<summary>시도한 뒤 답안 보기</summary>

[solution.py](solution.py)를 읽어 본인 코드와 비교합니다. 실행하면 코드에 적힌 실제 작업이 반복됩니다. 모델 단원은 요청이 다시 발생하며, 화면 안내 파일만 실행하는 단원은 브라우저에서 동작을 확인합니다.

</details>


[다음 단원](../../../part-03/05-api-and-db/README.md)
