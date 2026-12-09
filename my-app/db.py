# Part 02 복습: 내 Supabase 연결과 메모 CRUD 함수를 직접 작성합니다.
# 아직 내용은 주석뿐입니다. Part 02 전에는 app.py에서 import db를 추가하지 않습니다.
# 참고: part-02/07-crud-functions/db.py / 작성 순서: part-02/REVIEW.md

# [1] import와 환경 설정
# os, load_dotenv, create_client를 가져오고 load_dotenv()를 호출합니다.
# .env는 이 파일 옆이 아니라 과정 최상위에 있습니다.
# 실제 URL·키를 코드에 쓰거나 print로 출력하지 않습니다.

# [2] DBError와 get_client()
# DBError는 DB 요청 실패를 구분하기 위한 예외 클래스입니다.
# get_client는 환경변수에서 URL·키를 읽어 연결 도구를 반환합니다.
# 실제 DB 요청은 뒤의 execute()에서 발생합니다.

# [3] create_note(title, content)
# title·content를 딕셔너리로 묶어 learning_notes에 insert합니다.
# 메모 id와 created_at은 DB가 생성합니다. 반환된 첫 행을 다음 작업에 씁니다.

# [4] list_notes(limit=10)와 get_note(note_id)
# 목록은 행들의 리스트를 반환합니다. 메모가 없으면 []가 정상입니다.
# 상세 조회는 eq("id", ...)로 한 건만 찾습니다. 없으면 LookupError입니다.

# [5] update_note(note_id, title, content)와 delete_note(note_id)
# eq("id", ...)는 수정·삭제할 대상을 제한합니다. 이 조건을 빼지 않습니다.
# 대상이 없으면 LookupError, DB 요청 자체가 실패하면 DBError를 발생시킵니다.

# [6] 확인
# 내 crud_demo.py에서 생성 → 목록 → 상세 → 수정 → 삭제를 실행합니다.
# Part 03부터 내 app.py도 같은 함수들을 호출합니다. 함수 안에 input()은 넣지 않습니다.

# [프로젝트 응용] 테이블 이름·열·허용 길이를 바꾸면 SQL과 입력 모델도 함께 확인합니다.
# CREATE TABLE IF NOT EXISTS는 이미 있는 열의 조건을 바꾸지 않습니다.
