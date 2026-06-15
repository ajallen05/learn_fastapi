from typing import ClassVar
from pydantic import BaseModel,field_validator,computed_field

class Student(BaseModel):

    Name : str
    Age : int = 18

    Classes : ClassVar[dict[int,str]] = {val:f"{val-6} TH" for val in range(10,19)}

    Classes[7] = "1 ST"
    Classes[8] = "2 ND"
    Classes[9] = "3 RD"

    @field_validator("Age")
    @classmethod
    def ager(cls,value:int)->int:
        if value>18:
            value = 18
        elif value<5:
            value = 5
        return  value
    

    @field_validator("Name")
    @classmethod
    def namer(cls,value:str)->str:
        return value.title().strip()
    
    @computed_field
    @property
    def Class(self)->str:

        return Student.Classes[self.Age]
    

    def __str__(self):
        return f"{self.Name},aged {self.Age},of class {self.Class}"
    
    
    



Student1 = Student(Name="JAmes DONALD   ",Age=12)


print(Student1)