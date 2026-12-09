# my-app 통합 복습 참고: 함수의 역할과 파일 연결을 주석으로 읽어 봅니다.
from db import create_note, list_notes, get_note, update_note, delete_note

note = create_note("함수 연습", "내가 만든 DB 함수")
note_id = note["id"]
print("생성:", note)
print("목록:", list_notes(5))
print("상세:", get_note(note_id))
print("수정:", update_note(note_id, "새 제목", "새 내용"))
print("삭제:", delete_note(note_id))
