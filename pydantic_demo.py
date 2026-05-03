from distro import name
from pydantic import BaseModel, Field, EmailStr
from typing import Optional

## ----> we can also use regex for pattern matching in field 
## ----> or expressions for constraints
## ----> filed()function is for contrains or a apply limit on variable

class student(BaseModel):
    name : Optional[str] = Field(default="jayesh", min_length = 2, max_length=10)
    age : Optional[int] = None
    email : Optional[EmailStr] = None
    cgpa : Optional[float] = Field(default=None, ge=0, le=10, description="""
    cgpa of the student must be in between 0 to 10
    """)


new_student = {
    "age" : 19,
    "email" : "abh@gmail.com"
} 
## also use for validation name must be string and if not then it will give error

stu = student(**new_student)
print(stu)
dict_stu = stu.dict()
print(dict_stu['age'])

# json_stu = stu.model_dump_json()
# print(json_stu)