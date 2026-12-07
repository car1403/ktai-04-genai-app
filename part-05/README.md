# DB 상담 기록 기반 few-shot · 10시간

[전체 목차](../README.md) · [환경 준비](../SETUP.md)

같은 문의 유형·응답 성공·도움 됨 조건의 DB 기록을 최대 두 건 조회해 답변 방법의 예시로 사용합니다. 임베딩·pgvector 없이 실제 결과를 비교합니다.

| 단원 | 먼저 실행 | 직접 해 보기 | 시간 |
|---|---|---|---|
| [10. 선택한 상담 기록을 예시로 사용](10-few-shot-data/README.md) | [예제](10-few-shot-data/example.py) | [실습](labs/10-few-shot-data/README.md) | 3시간 |
| [11. 예시 적용 전후 비교](11-compare-few-shot/README.md) | [예제](11-compare-few-shot/example.py) | [실습](labs/11-compare-few-shot/README.md) | 3시간 |
| [12. 통합 실행 실습](12-integrated-demo/README.md) | [예제](12-integrated-demo/example.py) | [실습](labs/12-integrated-demo/README.md) | 4시간 |

단원 설명 → example.py → 실습 practice.py → 기록 review.md → 답안 solution.py 순서로 사용합니다. 실행 전 각 단원의 서버·DB·모델 준비를 확인합니다.

## 충분히 연습할 부분

선택한 DB 기록을 조회·포함하고 두 요청을 관찰한 뒤 전체 기능을 처음부터 연결합니다.
