from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models
from database import engine, SessionLocal
import schemas, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/register")
def register(emp: schemas.Register, db: Session = Depends(get_db)):
    existing = crud.get_employee_by_email(db, emp.empemail)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_employee(db, emp)

@app.post("/login")
def login(data: schemas.Login, db: Session = Depends(get_db)):
    emp = crud.get_employee_by_email(db, data.empemail)
    if not emp or emp.password != data.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": "Login successful"}

@app.get("/employees")
def get_employees(db: Session = Depends(get_db)):
    return crud.get_all_employees(db)

@app.patch("/salary/{empid}")
def update_salary(empid: int, salary: schemas.SalaryUpdate, db: Session = Depends(get_db)):
    emp = db.query(models.Employee).filter(models.Employee.empid == empid).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    emp.salary = salary.salary
    db.commit()
    return {"message": "Salary updated"}

@app.patch("/personaldetails/{empid}")
def update_personal(empid: int, data: schemas.PersonalDetails, db: Session = Depends(get_db)):
    emp = db.query(models.Employee).filter(models.Employee.empid == empid).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(emp, key, value)

    db.commit()
    return {"message": "Personal details updated"}

@app.delete("/delete/{empid}")
def delete_employee(empid: int, db: Session = Depends(get_db)):
    emp = crud.delete_employee(db, empid)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee deleted"}
