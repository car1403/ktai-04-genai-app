"""날짜를 비교하고, 기간에 포함되는 데이터만 골라 봅니다."""
from datetime import date

today = date(2026, 12, 9)
deadline = date(2026, 12, 12)

if today < deadline:
    print("아직 신청할 수 있습니다.")
elif today == deadline:
    print("오늘이 신청 마감일입니다.")
else:
    print("신청 기간이 지났습니다.")

records = [
    {"title": "첫 수업", "date": "2026-12-01"},
    {"title": "날짜 실습", "date": "2026-12-09"},
    {"title": "복습", "date": "2026-12-12"},
    {"title": "다음 달 수업", "date": "2027-01-05"},
]

start = date(2026, 12, 9)
end = date(2026, 12, 12)
print("기간에 포함되는 기록:")
for record in records:
    # YYYY-MM-DD 문자열을 date로 변환한 뒤 비교합니다.
    record_date = date.fromisoformat(record["date"])
    if start <= record_date <= end:
        print(record["title"], record["date"])

# 시작일과 종료일을 모두 포함합니다.
# 실습: 2026-12-01부터 2026-12-09까지로 조회 기간을 바꾸세요.
