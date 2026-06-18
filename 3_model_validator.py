from pydantic import BaseModel, EmailStr, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name : str
    email : EmailStr
    age : int 
    weight : float
    married : bool
    allergies : List[str]
    contact_details : Dict[str, str]

    @model_validator(mode='after')
    def validate_emergency_contacts(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model



def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print('inserted')

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print('updated ')


patient_info = {'name' : 'nitish', 'email' : 'abc@hdfc.com', 'age' : '65', 'weight':  75.2, 'married' : True, 'allergies' : ['pollen', 'dust'],  'contact_details' : {'Phone' : '2352462', 'emergency' : '235236'}}

patient1 = Patient(**patient_info) # validation -> type coercion 

#insert_patient_data(patient1) 

update_patient_data(patient1)
