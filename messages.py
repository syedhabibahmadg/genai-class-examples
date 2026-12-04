from langchain_core.messages import HumanMessage, SystemMessage
from llm import llm

messages = [
    SystemMessage("You are a patient Python tutor. Answer in two sentences."),
    HumanMessage("What is a list comprehension?"),
]
response = llm.invoke(messages)
print(type(response).__name__)
print(response.text)
