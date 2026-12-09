"""날짜 기반 키를 딕셔너리의 키와 데이터 ID로 사용합니다."""
from datetime import datetime

from date_keys import KOREA_TIME, create_record_key, get_daily_key

# 이 실습은 DB 없이 메모리에 저장합니다. 프로그램이 끝나면 데이터도 사라집니다.
records = {}


def add_memo(title):
    record_id = create_record_key("MEMO")
    # UUID를 쓰더라도 저장소의 중복 확인 조건은 별도로 둘 수 있습니다.
    while record_id in records:
        record_id = create_record_key("MEMO")
    record = {
        "id": record_id,
        "title": title,
        "day_key": get_daily_key("DAY"),
        "created_at": datetime.now(KOREA_TIME).isoformat(),
    }
    records[record_id] = record
    return record


first = add_memo("첫 번째 날짜 메모")
second = add_memo("두 번째 날짜 메모")
print("저장한 개수:", len(records))
print("첫 번째 ID:", first["id"])
print("두 번째 ID:", second["id"])

# 생성한 키를 그대로 사용하면 원하는 데이터 한 건을 꺼낼 수 있습니다.
target_id = first["id"]
print("ID로 조회:", records[target_id])

# id는 각 행을 구분하고 day_key는 같은 날의 데이터를 모을 때 사용합니다.
print("같은 날짜의 기록:")
target_day = first["day_key"]
for record in records.values():
    if record["day_key"] == target_day:
        print(record["title"])

# 실습: ID로 제목을 수정한 뒤 같은 ID의 데이터를 다시 조회하세요.
