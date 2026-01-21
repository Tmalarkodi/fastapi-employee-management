from pydantic import BaseModel
from typing import Optional

class Register(BaseModel):
    empid: int
    empname: str
    empphonenumber: str
    empemail: str
    password: str

class Login(BaseModel):
    empemail: str
    password: str

class SalaryUpdate(BaseModel):
    salary: int

class PersonalDetails(BaseModel):
    age: int
    fathername: str
    mothername: str
    address: str
    mothertongue: Optional[str] = None
