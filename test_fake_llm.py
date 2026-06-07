from fake_llm import FakeLLM

llm = FakeLLM()

result = llm.invoke(
    "You are a banking email analyst"
)

print(result.content)