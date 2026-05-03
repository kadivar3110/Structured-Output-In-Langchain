from typing import TypedDict


class Person(TypedDict):
    name : str
    age : int
    

new_person = Person(name = "John", age = 30)
print(new_person)


## this tpedDict is a only reprentation perpose 
## for validation we can use pydantic 