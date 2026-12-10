from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
  name:Annotated[str, Field(max_length=50,title='name of the patient',description='give the name of the patient in less than 50 chars' ,examples=['nitish','amit'])]
  age:int =Field(gt=0,lt=100)
  email:EmailStr
  linkedin_url:AnyUrl
  weight:Annotated[float,Field(gt=0,strict=True)]
  married:Annotated[bool,Field(default=None,description='is the patient married or not')]
  allergies:Annotated[Optional[List[str]],Field(default=None,max_length=5)]
  contact_details:Dict[str,str]

def update_patient_data(patient:Patient):
  print(patient.name)
  print(patient.age)
  print(patient.allergies)
  print(patient.married)
  print('updated')
patient_info={'name':'nitish','age':'30','email':'abc@gmail.com','linkedin_url':'http://linkedin.com/1322','weight':74.4,'married':True,'allergies':['pollen','dust'],'contact_details':{'phone':'2233456172'}}
patient1=Patient(**patient_info)
update_patient_data(patient1)