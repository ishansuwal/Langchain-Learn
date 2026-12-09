from langchain_community.document_loaders import TextLoader
from pathlib import Path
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

file_path = Path(__file__).parent / "hero.txt"

loader = TextLoader(str(file_path))

docs = loader.load()

print(docs)

print(docs[0].page_content)

print(docs[0].metadata)

chain = prompt | model | parser

print(chain.invoke({'topic': docs[0].page_content}))