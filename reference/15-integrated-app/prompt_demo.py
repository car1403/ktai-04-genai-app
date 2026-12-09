# my-app 통합 복습 참고: 함수의 역할과 파일 연결을 주석으로 읽어 봅니다.
from few_shot import load_examples, build_prompt
from llm import ask_llm

category = "요금"
question = "이번 달 요금을 안내해 주세요."
evidence = "이번 달 총액은 35,000원입니다."
examples = load_examples(category)
prompt = build_prompt(question, category, evidence, examples)
print("내가 구성한 실제 입력:", prompt)
# 여기서 실제 모델 요청이 발생합니다. 저장 재시도·목록 조회에서는 이 함수를 호출하지 않습니다.
result = ask_llm(prompt, provider="openai")
print(result)
