from typing import TypedDict


class Person(TypedDict):
    name: str
    age: int


new_Person: Person = {'name': 'raj', 'age': '45'}

print(new_Person)
