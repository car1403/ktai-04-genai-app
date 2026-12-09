from llm import ask_llm

provider = "openai"  # 본인이 연결한 제공사로 변경합니다.
prompt = "한국어로 짧게 답하세요. 질문: 비밀번호 재설정 메뉴를 알려 주세요."
result = ask_llm(prompt, provider)
print("모델:", result["model"])
print("응답:", result["answer"])
