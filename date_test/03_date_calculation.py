"""며칠 전·후와 두 날짜의 차이를 계산합니다."""
from datetime import date, datetime, timedelta

start = date(2026, 12, 9)
print("기준 날짜:", start)
print("하루 전:", start - timedelta(days=1))
print("7일 후:", start + timedelta(days=7))
print("30일 후:", start + timedelta(days=30))

# 일수는 날짜 객체끼리 뺀 결과의 days에서 읽습니다.
exam = date(2026, 12, 20)
remaining = exam - start
print("시험까지 남은 일수:", remaining.days)

# 시간·분 계산에는 datetime을 사용합니다.
class_start = datetime(2026, 12, 9, 14, 0)
class_end = class_start + timedelta(hours=2, minutes=30)
print("수업 시작:", class_start.strftime("%H:%M"))
print("수업 종료:", class_end.strftime("%H:%M"))

# 30일 후와 다음 달 같은 날짜는 다를 수 있습니다.
# 실습: 2026-12-28에서 7일 후를 구해 연도가 바뀌는지 확인하세요.
