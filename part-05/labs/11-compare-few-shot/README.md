# 실습 · 두 요청의 구성 관찰

[단원 설명](../../11-compare-few-shot/README.md) · [실습 목록](../README.md)

## 준비와 실행

같은 유형의 기록을 최소 한 건 선택하고 04 서버·DB·모델을 준비합니다. 실행마다 모델 요청 2건입니다.

## 직접 해 보기

1. provider를 맞추고 practice.py를 실행합니다.
2. 출력 파일의 두 request에서 few_shot=false·true를 찾습니다.
3. comparison_ready와 실제 used_count·selected_examples를 확인합니다.
4. 모델 응답 상태와 반환 문자열을 각각 기록합니다.
5. 다른 기록을 선택하거나 해제한 뒤 예시 조회 ID가 달라지는지 봅니다. 재실행하면 모델 요청 2건이 추가됩니다.

## 실행 결과 확인

두 요청의 입력과 예시 포함 여부를 확인합니다. comparison_ready는 두 모델 요청 성공과 예시 포함을 확인하는 값입니다.

[review.md](review.md)에 실제 출력·ID·상태를 기록합니다. 오류가 있으면 요청과 오류 문구도 적습니다.

<details>
<summary>시도한 뒤 답안 보기</summary>

[solution.py](solution.py)를 읽어 요청 구성과 실행 순서를 비교합니다. 답안도 실행하면 같은 기능과 모델 요청이 반복됩니다.

</details>

[다음 단원](../../../part-05/12-integrated-demo/README.md)
