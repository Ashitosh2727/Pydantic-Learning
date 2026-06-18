from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name : str
    email : EmailStr
    age : int 
    weight : float #kg
    height : float #mtr
    married : bool
    allergies : List[str]
    contact_details : Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / self.height**2)
        return bmi



def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print('inserted')

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print('BMI', patient.bmi)
    print('updated ')


patient_info = {'name' : 'nitish', 'email' : 'abc@hdfc.com', 'age' : '65', 'weight':  75.2, 'height' : 1.72, 'married' : True, 'allergies' : ['pollen', 'dust'],  'contact_details' : {'Phone' : '2352462', 'emergency' : '235236'}}

patient1 = Patient(**patient_info) # validation -> type coercion 

#insert_patient_data(patient1) 

update_patient_data(patient1)
