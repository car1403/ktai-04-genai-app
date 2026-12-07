# 실습 · 실제 모델 응답

[단원 설명](../../06-real-llm/README.md) · [실습 목록](../README.md)

## 준비와 실행

실제 모델 하나를 설정하고 04 서버를 켭니다. save=false·few_shot=false로 확인합니다.

practice.py를 실행할 때마다 실제 모델 요청 1건이 발생합니다. DB 저장·예시 조회는 하지 않습니다.

## 직접 해 보기

1. provider를 연결 가능한 제공사로 맞춥니다.
2. question을 새 문장으로 바꾸고 실행합니다.
3. record.model·record.answer·record.status를 읽습니다.
4. 요청의 question·evidence와 응답의 record.answer·model 항목을 찾습니다.
5. saved=false가 오류가 아닌 이유를 설명합니다.

## 결과 확인

200·answered이면 모델 응답 성공입니다. 실제 모델명과 반환 문자열을 기록합니다. 502는 모델 설정·연결을 확인합니다.

[review.md](review.md)에 아래 항목을 적습니다. 실패했다면 예상·실제 결과·고친 점을 함께 기록합니다.

<details>
<summary>시도한 뒤 답안 보기</summary>

[solution.py](solution.py)를 읽어 본인 코드와 비교합니다. 실행하면 코드에 적힌 실제 작업이 반복됩니다. 모델 단원은 요청이 다시 발생하며, 화면 안내 파일만 실행하는 단원은 브라우저에서 동작을 확인합니다.

</details>


[다음 단원](../../07-prompt-and-storage/README.md)
