"""날짜별 묶음 키와 개별 데이터의 키가 어떻게 다른지 확인합니다."""
from datetime import datetime

from date_keys import KOREA_TIME, create_record_key, get_daily_key

now = datetime.now(KOREA_TIME)

# [1] 하루 단위 묶음: 같은 날짜에는 같은 문자열입니다.
print("날짜 묶음 키 1:", get_daily_key("ORDER"))
print("날짜 묶음 키 2:", get_daily_key("ORDER"))

# [2] 초 단위 키: 같은 초에 실행되면 두 문자열이 같을 수 있습니다.
second_key = "MEMO-" + now.strftime("%Y%m%d-%H%M%S")
print("초 단위 키:", second_key)

# [3] 마이크로초를 붙여도 모든 환경에서 중복이 없다고 보장할 수는 없습니다.
microsecond_key = "MEMO-" + now.strftime("%Y%m%d-%H%M%S-%f")
print("마이크로초 키:", microsecond_key)

# [4] 개별 데이터에는 날짜·시각 뒤에 UUID 전체를 추가합니다.
key1 = create_record_key("MEMO")
key2 = create_record_key("MEMO")
print("개별 기록 키 1:", key1)
print("개별 기록 키 2:", key2)
print("두 키가 다른가요?", key1 != key2)

# 키는 숫자가 아니라 문자열로 보관합니다. 구분 기호와 날짜 모양을 유지합니다.
# 실습: prefix를 CHAT으로 바꿔 상담 기록용 키를 만들어 보세요.
