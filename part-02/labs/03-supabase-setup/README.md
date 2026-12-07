# 실습 · Supabase 첫 설정

[단원 설명](../../03-supabase-setup/README.md) · [실습 목록](../README.md)

## 준비와 실행

브라우저에서 본인 계정으로 로그인하고 04 .venv를 선택합니다. FastAPI 서버는 필요하지 않습니다.

practice.py는 Supabase SDK 객체만 준비합니다. 실제 조회 성공 여부는 다음 단계의 목록 조회로 확인합니다. 모델 요청은 없습니다.

## 직접 해 보기

1. 단원 설명 순서대로 로그인·조직·프로젝트를 준비합니다.
2. schema.sql 전체를 SQL Editor에서 실행합니다.
3. check_setup.sql을 블록별로 실행해 테이블·열·기본값·행 개수를 확인합니다.
4. .env에 같은 프로젝트의 URL·Secret key를 저장합니다. 값은 기록지에 적지 않습니다.
5. practice.py 실행 후 단원의 02-list-notes.py와 01-create-note.py를 실행합니다.
6. Table Editor에서 생성한 메모와 같은 ID를 찾습니다.

## 결과 확인

두 테이블과 열 구조가 보이고, Python 조회·생성이 성공해야 합니다. 초기 count=0이나 목록 []은 정상입니다. client 준비 완료 안내만으로 연결 성공이라고 판단하지 않습니다.

[review.md](review.md)에 아래 항목을 적습니다. 실패했다면 예상·실제 결과·고친 점을 함께 기록합니다.

<details>
<summary>시도한 뒤 답안 보기</summary>

[solution.py](solution.py)를 읽어 본인 코드와 비교합니다. 실행하면 코드에 적힌 실제 작업이 반복됩니다. 모델 단원은 요청이 다시 발생하며, 화면 안내 파일만 실행하는 단원은 브라우저에서 동작을 확인합니다.

</details>


[다음 단원](../../../part-02/04-save-and-read/README.md)
