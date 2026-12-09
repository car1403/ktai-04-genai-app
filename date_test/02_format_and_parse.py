"""날짜를 문자열로 바꾸고, 문자열을 다시 날짜로 읽습니다."""
from datetime import datetime

# 고정 날짜를 사용하므로 여러 번 실행해도 같은 결과가 나옵니다.
lesson = datetime(2026, 12, 9, 14, 5, 3)

# strftime: 날짜 객체 → 원하는 모양의 문자열
print("화면 표시:", lesson.strftime("%Y-%m-%d %H:%M:%S"))
print("한국어 표시:", lesson.strftime("%Y년 %m월 %d일"))
print("파일 이름용:", lesson.strftime("%Y%m%d_%H%M%S"))

# strptime: 문자열 → 날짜 객체. 문자열의 모양과 형식이 일치해야 합니다.
text = "2026-12-25"
parsed = datetime.strptime(text, "%Y-%m-%d")
print("문자열에서 읽은 연도:", parsed.year)
print("문자열에서 읽은 월:", parsed.month)
print("문자열에서 읽은 일:", parsed.day)

# %m은 월, %M은 분입니다. 대소문자를 구분합니다.
# 실습: '2026/12/31 18:30'을 읽고 '20261231_1830'으로 출력하세요.
