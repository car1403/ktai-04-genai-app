from few_shot import load_examples, build_prompt
from llm import ask_llm

category = "요금"
question = "이번 달 요금을 안내해 주세요."
evidence = "이번 달 총액은 35,000원입니다."
examples = load_examples(category)
prompt = build_prompt(question, category, evidence, examples)
print("내가 구성한 실제 입력:", prompt)
result = ask_llm(prompt, provider="openai")
print(result)
