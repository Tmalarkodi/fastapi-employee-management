from sqlalchemy import Column, Integer, String
from database import Base

class Employee(Base):
    __tablename__ = "employees"

    empid = Column(Integer, primary_key=True, index=True)
    empname = Column(String, nullable=False)
    empphonenumber = Column(String, nullable=False)
    empemail = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)

    salary = Column(Integer, nullable=True)

    age = Column(Integer, nullable=True)
    fathername = Column(String, nullable=True)
    mothername = Column(String, nullable=True)
    address = Column(String, nullable=True)
    mothertongue = Column(String, nullable=True)
