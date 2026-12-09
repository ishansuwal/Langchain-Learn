from  pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):

    name: str = 'love'
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default=8, description='A decimal value representing cgpa of the student')

new_student = {'age':20, 'email':'aabc@gmail.com', 'cgpa':5}

student = Student(**new_student)

student_dict = dict(student)

print(student_dict['age'])

student_json = student.model_dump_json()

print(student_json)
