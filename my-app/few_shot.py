# Part 05 복습: 선택된 과거 대화를 현재 질문의 예제로 붙입니다.
# 참고: part-05/14-build-few-shot/few_shot.py

# [1] 내 db.py에서 DBError와 get_client를 import합니다.
# [2] load_examples(category)
# 같은 category, status="answered", helpful=True인 최근 대화를 최대 두 건 조회합니다.
# 예제가 없으면 [], DB 연결·조회 실패면 DBError입니다. 두 상황을 구분합니다.
# [3] format_examples(examples)
# 반복문으로 과거 질문·자료·답변을 lines에 넣고 "\n".join(lines)로 연결합니다.
# [4] build_prompt(question, category, evidence, examples)
# 과거 예제 영역과 현재 문의 영역을 따로 만듭니다.
# 예제가 0건이면 현재 질문과 자료만 넣습니다.
# [5] app.py의 answer_question에서 조회 → 구성 → 실제 모델 호출 순서로 연결합니다.
# 이 파일은 입력 문자열을 준비합니다. 실제 호출은 llm.py의 ask_llm이 담당합니다.
