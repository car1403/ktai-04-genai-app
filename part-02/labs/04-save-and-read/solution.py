# 자신이 만든 메모 ID를 조회·수정·삭제에 이어서 사용합니다.
from api import create_note, list_notes, get_note, update_note, delete_note
title = "나의 학습 메모"
content = "Supabase의 CRUD를 연습합니다."
note = create_note(title, content)
note_id = note["id"]
print("C 생성:", note)
print("R 목록:", list_notes(5))
print("R 한 건:", get_note(note_id))
print("U 수정:", update_note(note_id, "수정한 제목", "수정한 내용"))
print("D 삭제:", delete_note(note_id))
