from sqlalchemy.orm import Session 
from database import SessionLocal, engine, Base 
from typing import List 
from fastapi import FastAPI, HTTPException, Depends
from models import Employee as EmployeeModel
from schemas import EmployeeCreate, EmployeeUpdate, EmployeeOut
from crud import get_employees, get_employee, create_employee, update_employee, delete_employee

Base.metadata.create_all(bind=engine) 

app = FastAPI() 

def get_db():
    db = SessionLocal() # Open a connection to the database
    try:
        yield db # gives it to the endpoint function
    finally:
        db.close() # Close the connection after use
        
'''
get_db() is a helper function that:
Creates a database session (SessionLocal()).
Yields it (gives it to the endpoint function).
Closes it after the request is done (even if there was an error).


Depends(get_db) tells FastAPI:
“Before calling this endpoint function, please run get_db() and give me whatever it returns as the db parameter.”
'''

@app.post("/employees", response_model = EmployeeOut)
def create_employee_data(employee: EmployeeCreate, db : Session = Depends(get_db)):
    return create_employee(db=db, employee=employee) 

@app.get("/employees", response_model=List[EmployeeOut])
def get_employees_data(db : Session = Depends(get_db)):
    return get_employees(db=db)


@app.get("/employees/{employee_id}", response_model=EmployeeOut) 
def get_employee_data(employee_id: int, db: Session = Depends(get_db)):
    db_employee = get_employee(db=db, employee_id=employee_id)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_employee

@app.put("/employees/{employee_id}", response_model=EmployeeOut)
def update_employee_data(employee_id: int, employee: EmployeeUpdate, db: Session = Depends(get_db)):
    db_employee = update_employee(db=db, employee_id=employee_id, employee=employee)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_employee


@app.delete("/employees/{employee_id}", response_model=dict)
def delete_employee_data(employee_id: int, db: Session = Depends(get_db)):
    db_employee = delete_employee(db=db, employee_id=employee_id)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"detail": "Employee deleted successfully"}

