from few_shot import load_examples

category = "요금"
examples = load_examples(category)
print("가져온 예제 수:", len(examples))
for example in examples:
    print("질문:", example["question"])
    print("답변:", example["answer"])
