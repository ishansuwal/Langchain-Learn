from langchain_groq import ChatGroq
import os
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.5,
    api_key=os.getenv("GROQ_API_KEY")
)


class Person(BaseModel):

    name: str = Field(description="Name of the person")
    age: int = Field(description="Age of the person")
    city: str = Field(description="City this person lives in")

parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template="Generate the name, age and city of a fictional {place} person \n {format_instruction}",
    input_variables=['place'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

prompt =  template.invoke({'place': 'nepali'})

print(prompt)

result = model.invoke(prompt)

final_result = parser.parse(result.content)

# chain = template | model | parser

# final_result = chain.invoke({'place': 'chinese'})

print(final_result)