
from fastapi import FastAPI, HTTPException
from crudpydantic import Employee
from typing import List


employees_db: List[Employee] = []

app = FastAPI()


# 1. read all employees


@app.get('/')
def home():
    return {'message':'welcome of employee website'}

@app.get('/employee', response_model=List[Employee])
def get_employees():
    return employees_db


# 2. read specific employee

@app.get('/employees/{emp_id}', response_model=Employee)
def get_employee(emp_id: int):

    for index, employee in enumerate(employees_db):

        if employee.id == emp_id:
            return employees_db[index]

    raise HTTPException(
        status_code=404,
        detail='employee not found'
    )


# 3. add an employee

@app.post('/employees', response_model=Employee)
def add_employee(new_emp: Employee):

    for employee in employees_db:

        if employee.id == new_emp.id:
            raise HTTPException(
                status_code=400,
                detail='employee already exist'
            )

    employees_db.append(new_emp)

    return new_emp


# 4. update an employee

@app.put('/update_employee/{emp_id}', response_model=Employee)
def update_employee(emp_id: int, updated_employee: Employee):

    for index, employee in enumerate(employees_db):

        if employee.id == emp_id:

            employees_db[index] = updated_employee

            return updated_employee

    raise HTTPException(
        status_code=404,
        detail='Employee not found'
    )


# 5. delete an employee

@app.delete('/delete_employee/{employee_id}')
def delete_employee(employee_id: int):

    for index, employee in enumerate(employees_db):

        if employee.id == employee_id:

            del employees_db[index]

            return {'message': 'employee deleted successfully'}

    raise HTTPException(
        status_code=404,
        detail='Employee not found'
    )

        
    
        


        



