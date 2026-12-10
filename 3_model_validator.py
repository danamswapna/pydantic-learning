from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator,model_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
  name:str
  email:EmailStr
  age:int
  weight:float
  married:bool
  allergies:List[str]
  contact_details:Dict[str,str]

  @model_validator(mode='after')
  def validate_emergency_contact(cls,model):
    if model.age >60 and 'emergency'not in model.contact_details:
      raise ValueError('patients older than 60 have an emergency contact')
    return model



def update_patient_data(patient:Patient):
  print(patient.name)
  print(patient.age)
  print(patient.allergies)
  print(patient.married)
  print('updated')
patient_info={'name':'nitish','age':'65','email':'abc@icic.com','linkedin_url':'http://linkedin.com/1322','weight':74.4,'married':True,'allergies':['pollen','dust'],'contact_details':{'phone':'2233456172','emergency':'234566'}}
patient1=Patient(**patient_info)
update_patient_data(patient1)
  