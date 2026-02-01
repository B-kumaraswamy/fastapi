from fastapi import FastAPI, HTTPException 
from emp_db import Employee 
from typing import List

employees_db : List[Employee] = []

app = FastAPI()

@app.get("/employee", response_model=List[Employee])
def get_employee():
    return employees_db 

@app.post("/employee", response_model=Employee) 
def create_employee(employee: Employee):
    for index, emp in enumerate(employees_db): 
        if emp.id == employee.id:
            raise HTTPException(status_code=400, detail="Employee with this ID already exists") 
    employees_db.append(employee)
    return employee 

