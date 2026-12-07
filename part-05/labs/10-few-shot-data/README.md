# 실습 · DB 기록을 예시로 사용

[단원 설명](../../10-few-shot-data/README.md) · [실습 목록](../README.md)

## 준비와 실행

04 서버·Supabase·실제 모델과 같은 유형의 선택 기록을 준비합니다. practice.py 실행은 모델 요청 1건입니다.

## 직접 해 보기

1. GET /api/examples로 선택 기록과 ID를 조회합니다.
2. provider·category·question을 맞추고 practice.py를 실행합니다.
3. few_shot.used_count와 examples에서 실제 사용 기록을 찾습니다.
4. 서버 Terminal에서 예시 영역과 현재 문의 영역을 확인합니다.
5. few_shot=false로 한 번 더 요청해 예시 수가 0인지 확인합니다. 추가 모델 요청 1건입니다.

## 실행 결과 확인

최대 두 건의 DB 기록을 프롬프트에 넣고 실제 응답을 받으면 됩니다. 예시 0건은 기본 요청, DB 조회 실패는 503으로 구분합니다.

[review.md](review.md)에 실제 출력·ID·상태를 기록합니다. 오류가 있으면 요청과 오류 문구도 적습니다.

<details>
<summary>시도한 뒤 답안 보기</summary>

[solution.py](solution.py)를 읽어 요청 구성과 실행 순서를 비교합니다. 답안도 실행하면 같은 기능과 모델 요청이 반복됩니다.

</details>

[다음 단원](../../../part-05/11-compare-few-shot/README.md)
