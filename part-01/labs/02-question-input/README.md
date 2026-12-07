# 실습 · 입력 검사

[단원 설명](../../02-question-input/README.md) · [실습 목록](../README.md)

## 준비와 실행

04 서버를 켭니다. DB·모델 연결은 필요하지 않습니다.

practice.py는 POST /api/echo를 한 번 요청합니다. 모델 요청은 없습니다.

## 직접 해 보기

1. 정상 question·category로 200을 확인합니다.
2. question을 공백만 있는 문자열로 바꾸고 422의 detail을 읽습니다.
3. question을 501자로 보내 길이 제한을 확인합니다. Python에서는 "가" * 501로 만들 수 있습니다.
4. category를 허용하지 않는 값으로 바꾸고 다시 확인합니다.
5. 정상 값으로 되돌려 같은 파일이 다시 성공하는지 확인합니다.

## 결과 확인

문제 입력을 고치면 200으로 돌아옵니다. 422의 loc·msg에서 어떤 필드가 문제인지 찾습니다.

[review.md](review.md)에 아래 항목을 적습니다. 실패했다면 예상·실제 결과·고친 점을 함께 기록합니다.

<details>
<summary>시도한 뒤 답안 보기</summary>

[solution.py](solution.py)를 읽어 본인 코드와 비교합니다. 실행하면 코드에 적힌 실제 작업이 반복됩니다. 모델 단원은 요청이 다시 발생하며, 화면 안내 파일만 실행하는 단원은 브라우저에서 동작을 확인합니다.

</details>


[다음 단원](../../../part-02/03-supabase-setup/README.md)
