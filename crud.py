from sqlalchemy.orm import Session
from models import Employee

def create_employee(db: Session, emp):
    db_emp = Employee(**emp.dict())
    db.add(db_emp)
    db.commit()
    db.refresh(db_emp)
    return db_emp

def get_employee_by_email(db: Session, email: str):
    return db.query(Employee).filter(Employee.empemail == email).first()

def get_all_employees(db: Session):
    return db.query(Employee).all()

def delete_employee(db: Session, empid: int):
    emp = db.query(Employee).filter(Employee.empid == empid).first()
    if emp:
        db.delete(emp)
        db.commit()
    return emp
