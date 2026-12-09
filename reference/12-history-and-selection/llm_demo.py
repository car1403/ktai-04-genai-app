# my-app 통합 복습 참고: 함수의 역할과 파일 연결을 주석으로 읽어 봅니다.
from llm import ask_llm

provider = "openai"  # 본인이 연결한 제공사로 변경합니다.
prompt = "한국어로 짧게 답하세요. 질문: 비밀번호 재설정 메뉴를 알려 주세요."
# 여기서 실제 모델 요청이 발생합니다. 저장 재시도·목록 조회에서는 이 함수를 호출하지 않습니다.
result = ask_llm(prompt, provider)
print("모델:", result["model"])
print("응답:", result["answer"])
