"""현재 날짜와 시간에서 필요한 값을 꺼내 봅니다."""
from datetime import date, datetime

# 실행하는 컴퓨터의 날짜·시간 설정을 사용합니다.
today = date.today()
now = datetime.now()

print("오늘 날짜:", today)
print("현재 날짜와 시간:", now)
print("연도:", today.year)
print("월:", today.month)
print("일:", today.day)
print("시:", now.hour)
print("분:", now.minute)
print("초:", now.second)

# weekday()는 월요일 0부터 일요일 6까지의 숫자를 반환합니다.
weekdays = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
print("요일:", weekdays[today.weekday()])

# 실습: 현재 시각의 hour 값이 12보다 작으면 '오전', 아니면 '오후'를 출력하세요.
