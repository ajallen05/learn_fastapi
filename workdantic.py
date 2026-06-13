from pydantic import BaseModel,field_validator

class Student(BaseModel):

    Name : str
    Age : int = 18
    Class : str = "12th"

    def __str__(self):
        return f"{self.Name} of class {self.Class}"
    

    @field_validator("Name")
    @classmethod
    def titler(cls,value:str)->str:

        return value.title().strip()
    



Student1 = Student(Name="JAmes DONALD   ")

print(Student1)