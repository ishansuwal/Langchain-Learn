from langchain_groq import  ChatGroq
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = PromptTemplate(
    template="Generate 5 interesting facts about {topic}",
    input_variables=['topic']
)

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.5,
    api_key=os.getenv("GROQ_API_KEY")
)

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({'topic': 'Nepal'})

chain.get_graph().print_ascii()

print(result)
