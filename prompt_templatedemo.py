from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

template = PromptTemplate.from_template(
    "Explain {topic} simply."
)

prompt = template.invoke(
    {"topic": "Polymorphism"}
)

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

response = llm.invoke(prompt)

print(response.content)