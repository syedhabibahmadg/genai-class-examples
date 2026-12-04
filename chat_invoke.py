from llm import llm

response = llm.invoke("Explain what an API is in one sentence.")
print(response.text)
