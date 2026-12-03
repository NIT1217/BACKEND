
from pydantic import BaseModel,Field


# type validation using Pydentic

class Patient(BaseModel):
    name: str
    age: int

patient1 = Patient(name='nitish', age=21)

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)

insert_patient_data(patient1)



# Data Validation using Pydantic 

class data_validation(BaseModel):
    name:str=Field(max_length=20)
    age:int=Field(gt=0, lt=100)
    weight:float=Field(gt=0)
    

obj1 = data_validation(name='nitish', age=2, weight=5)

def val(patient2: data_validation):
    print(patient2.name)
    print(patient2.age)
    print(patient2.weight)
    

val(obj1)

obj2=data_validation(name='askjbfsjhfdsvfjshgjhscjhsv',age=13,weight=1)




        
