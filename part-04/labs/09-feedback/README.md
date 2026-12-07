# 실습 · 상담 기록 선택

[단원 설명](../../09-feedback/README.md) · [실습 목록](../README.md)

## 준비와 실행

04 서버·Supabase와 저장된 answered 기록을 준비합니다. 모델 요청은 발생하지 않습니다.

## 직접 해 보기

1. practice.py의 helpful=False와 선택할 기록의 ID를 확인합니다.
2. 실행 중 y를 입력하면 선택 상태를 바꾸고, Enter면 건너뜁니다.
3. 특정 기록은 Swagger의 POST /api/feedback에서 실제 ID로 지정합니다.
4. GET 목록에서 helpful 값 변경을 확인합니다.
5. Part 05에서 사용할 기록을 helpful=true로 한 건 이상 선택합니다.

## 실행 결과 확인

선택한 같은 ID의 helpful 값이 바뀌고 DB에 남는지 확인합니다. false는 제외, null은 아직 선택하지 않은 상태입니다.

[review.md](review.md)에 실제 출력·ID·상태를 기록합니다. 오류가 있으면 요청과 오류 문구도 적습니다.

<details>
<summary>시도한 뒤 답안 보기</summary>

[solution.py](solution.py)를 읽어 요청 구성과 실행 순서를 비교합니다. 답안도 실행하면 같은 기능과 모델 요청이 반복됩니다.

</details>

[다음 단원](../../../part-05/10-few-shot-data/README.md)
