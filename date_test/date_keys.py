"""다른 실습 파일에서 가져다 쓸 날짜 기반 키 생성 함수입니다."""
from datetime import datetime, timedelta, timezone
from uuid import uuid4

# UTC보다 9시간 빠른 한국 시각을 사용합니다.
# 서버의 현지 시각 설정이 달라도 같은 기준으로 키를 생성합니다.
KOREA_TIME = timezone(timedelta(hours=9))


def get_daily_key(prefix="ORDER"):
    """같은 날짜의 데이터를 묶는 키. 같은 날에는 같은 값이 나옵니다."""
    now = datetime.now(KOREA_TIME)
    return prefix + "-" + now.strftime("%Y%m%d")


def create_record_key(prefix="MEMO"):
    """개별 데이터용 키: 한국 날짜·시각 + UUID 전체를 붙입니다."""
    now = datetime.now(KOREA_TIME)
    time_text = now.strftime("%Y%m%d-%H%M%S-%f")
    random_text = uuid4().hex
    # %f는 초보다 작은 단위인 마이크로초 6자리입니다.
    # 날짜·시각만 사용하면 동시에 만든 키가 겹칠 수 있어 UUID를 추가합니다.
    # 이 값은 데이터 구별용입니다. 비밀번호나 로그인 토큰으로 쓰지 않습니다.
    return prefix + "-" + time_text + "-" + random_text
