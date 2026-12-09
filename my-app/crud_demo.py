# Part 02 복습: 내가 만든 db.py 함수를 차례로 호출합니다.
# 참고: part-02/07-crud-functions/crud_demo.py

# [1] db에서 다섯 CRUD 함수를 import합니다.
# [2] create_note로 한 건을 만들고 반환값을 note에 저장합니다.
# [3] note["id"]를 note_id에 저장합니다. 다음 조회·수정·삭제가 이 ID를 사용합니다.
# [4] list_notes → get_note → update_note의 반환값을 각각 출력합니다.
# [5] 마지막에 delete_note(note_id)를 호출하고 삭제 결과를 출력합니다.
# Table Editor에서 행을 살펴보려면 마지막 삭제 호출을 잠시 주석 처리합니다.
# 확인 후에는 본인이 만든 ID만 삭제합니다.
#
# 실행: my-app 폴더에서 ..\.venv\Scripts\python.exe crud_demo.py
# macOS: ../.venv/bin/python crud_demo.py
# 서버를 켤 필요 없이 Python에서 Supabase에 직접 요청합니다.
