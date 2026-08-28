from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class Student(BaseModel):
    name: str
    age: Optional[int]
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default=5,
                        description='the decimal value representing the cgpa of the student')


new_student = {'name': 'Raj Malhotra', 'age': '67',
               'email': 'raj@gmail.com', 'cgpa': 7.3}
another_student = Student(name='Rishi', age=54,
                          email='rishi@56gmail.com', cgpa=9.7)

student = Student(**new_student)

print(student)
print(another_student)

# change the format

student_dict = dict(student)

print(student_dict['cgpa'])

another_student_json = another_student.model_dump_json()
print(another_student_json)
