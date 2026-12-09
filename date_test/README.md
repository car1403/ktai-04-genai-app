# 날짜와 날짜 기반 키 실습

[04 전체 목차](../README.md)

Python 기본 라이브러리만 사용합니다. DB·LLM·API 키와 추가 패키지 설치는 필요하지 않습니다.

## 실행 순서

| 파일 | 실습 내용 |
|---|---|
| [01_today.py](01_today.py) | 현재 날짜·시간·요일, 연·월·일 꺼내기 |
| [02_format_and_parse.py](02_format_and_parse.py) | 날짜 ↔ 문자열 변환 |
| [03_date_calculation.py](03_date_calculation.py) | 며칠 전·후, 남은 일수, 수업 종료 시각 |
| [04_compare_and_filter.py](04_compare_and_filter.py) | 날짜 비교와 기간별 데이터 조회 |
| [05_make_date_keys.py](05_make_date_keys.py) | 날짜·시각·UUID로 키 생성 |
| [06_save_records.py](06_save_records.py) | 생성한 키로 메모 저장·조회·날짜별 조회 |
| [date_keys.py](date_keys.py) | 05·06에서 사용하는 키 생성 함수 |

각 파일의 주석을 읽고 실행한 뒤, 마지막 `실습` 안내대로 코드를 바꿔 봅니다. date_keys.py는 함수 정의 파일이므로 단독 실행하면 출력이 없습니다.

## 실행하기

Windows PowerShell에서:

```powershell
cd C:\ktai\ktai-04-genai-app\date_test
py 01_today.py
py 02_format_and_parse.py
py 03_date_calculation.py
py 04_compare_and_filter.py
py 05_make_date_keys.py
py 06_save_records.py
```

macOS에서는 이 폴더로 이동한 뒤 `python3 01_today.py`처럼 실행합니다. VS Code에서는 현재 선택한 Python으로 각 파일을 실행해도 됩니다.

02~04는 고정 날짜를 사용하므로 실행 결과를 비교하기 쉽습니다. 01은 실행 컴퓨터의 현재 시각, 05~06의 키는 UTC+9 한국 시각을 사용합니다.

## 자주 쓰는 날짜 형식

| 형식 | 의미 | 예 |
|---|---|---|
| `%Y-%m-%d` | 연도-월-일 | `2026-12-09` |
| `%Y%m%d` | 구분 기호 없는 날짜 | `20261209` |
| `%H:%M:%S` | 24시간제 시:분:초 | `14:05:03` |
| `%f` | 마이크로초 6자리 | `123456` |

`%m`은 월, `%M`은 분입니다. `strftime`은 날짜를 문자열로 바꾸고, `strptime`은 지정한 형식의 문자열을 날짜로 읽습니다. 실제로 없는 날짜나 맞지 않는 형식은 오류가 납니다.

## 날짜로 키 만들기

| 방식 | 예시 모양 | 사용 목적 |
|---|---|---|
| 날짜만 사용 | `ORDER-20261209` | 하루 단위 묶음. 같은 날에는 같은 키 |
| 날짜+초 | `MEMO-20261209-140503` | 시간 표시. 같은 초에는 중복될 수 있음 |
| 날짜+마이크로초+UUID | `MEMO-20261209-140503-123456-UUID전체` | 개별 데이터 구별 |

```python
from date_keys import create_record_key, get_daily_key

day_key = get_daily_key("ORDER")
record_id = create_record_key("CHAT")
print(day_key)
print(record_id)
```

날짜만으로는 개별 기록의 중복을 막을 수 없습니다. 개별 키에는 UUID 전체를 덧붙여 충돌 가능성을 매우 낮춥니다. 실제 DB에서는 PRIMARY KEY 또는 UNIQUE 조건도 함께 사용합니다. 하루 묶음 키는 여러 기록에 같은 값으로 저장할 수 있습니다.

키는 문자열입니다. UUID 전체는 32자리 16진수로 만들어집니다. 예시의 `UUID전체`라는 글자가 실제 키에 들어가는 것은 아닙니다.

이 예제의 키는 **04 과정의 UUID 열에 바로 넣을 수 없습니다.** 04의 메모·상담 id는 UUID 형식이고, 여기서 만든 키는 날짜와 접두사가 붙은 문자열이기 때문입니다. DB에 사용하려면 별도의 text 열로 저장하거나 키 열을 text로 설계합니다.

06 실습은 메모리 딕셔너리만 사용합니다. 파일이나 DB에 자동 저장되지는 않습니다.
