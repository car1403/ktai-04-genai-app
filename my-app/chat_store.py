# Part 04 복습: 대화 내용을 DB에 저장·조회하고 예제로 선택합니다.
# 참고: part-04/12-history-and-selection/chat_store.py
# 먼저 11단원 SQL로 ktai_chat_logs 테이블을 준비합니다.

# [1] datetime·timezone·uuid4, 내 db.py의 DBError·get_client를 import합니다.
# [2] make_record(...)
# 질문·답변·유형·모델을 하나의 딕셔너리로 묶습니다.
# 상담 ID는 이 함수가 uuid4()로 만듭니다. 메모의 DB 자동 ID와 다릅니다.
# helpful=None은 아직 예제 사용 여부를 선택하지 않은 상태입니다.
# [3] save_chat(record)
# 처음에는 새 상담을 저장합니다. 같은 ID의 재시도는 기존 행을 유지합니다.
# upsert의 ignore_duplicates=True는 기존 예제 선택을 덮어쓰지 않게 합니다.
# [4] list_chats(limit=10)
# 최근 대화 목록을 반환합니다. 데이터가 없으면 []입니다.
# [5] select_chat(record_id, helpful)
# 해당 상담 한 건의 helpful만 바꿉니다. True는 예제 선택, False는 해제입니다.
# 없는 ID는 LookupError, DB 요청 실패는 DBError로 구분합니다.
# 여기서는 모델을 호출하지 않습니다. 저장 재시도도 기존 답변을 그대로 사용합니다.
