
from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel, Field
from fastapi.responses import JSONResponse
from typing import Annotated
import json


app = FastAPI()


# Load and Save JSON Data:These are the helper functions

def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data


def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f, indent=4)



# Patient Model: these are the pydantic model


class Patient(BaseModel):
    id: Annotated[str, Field(..., description='ID of the patient')]
    name: Annotated[str, Field(..., description='Name of the patient')]
    city: Annotated[str, Field(..., description='City of the patient')]
    age: Annotated[int, Field(..., gt=0, lt=120)]
    gender: Annotated[str, Field(..., description='Gender of the patient')]
    height: Annotated[float, Field(..., gt=0, description='Height in meters')]
    weight: Annotated[float, Field(..., gt=0, description='Weight in kg')]



# POST Endpoint
# Create Patient


@app.post('/create')
def create_patient(patient1: Patient):

    # Load existing data
    data = load_data()

    # Check if patient already exists
    if patient1.id in data:
        raise HTTPException(
            status_code=400,
            detail='Patient already exists'
        )

    # Add patient to data
    data[patient1.id] = patient1.model_dump(exclude=['id'])

    # Save data
    save_data(data)

    return JSONResponse(
        status_code=201,
        content={'message': 'Patient created successfully'}
    )



# Update Patient Model


class Patient_update(BaseModel):
    name: str | None = None
    city: str | None = None
    age: int | None = Field(default=None, gt=0, lt=120)
    gender: str | None = None
    height: float | None = Field(default=None, gt=0)
    weight: float | None = Field(default=None, gt=0)



# PUT Endpoint
# Update Patient


@app.put('/edit/{patient_id}')
def update_patient(
    patient_id: str,
    patient_update: Patient_update
):

    # Load existing data
    data = load_data()

    # Check if patient exists
    if patient_id not in data:
        raise HTTPException(
            status_code=404,
            detail='Patient not found'
        )

    # Get existing patient information
    existing_patient_info = data[patient_id]

    # Convert Pydantic model into dictionary
    updated_patient_info = patient_update.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    # Update existing information
    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value

    # Save updated patient
    data[patient_id] = existing_patient_info

    save_data(data)

    return JSONResponse(
        status_code=200,
        content={'message': 'Patient updated successfully'}
    )



# DELETE Endpoint
# Delete Patient


@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):

    # Load existing data
    data = load_data()

    # Check if patient exists
    if patient_id not in data:
        raise HTTPException(
            status_code=404,
            detail='Patient not found'
        )

    # Delete patient
    del data[patient_id]

    # Save updated data
    save_data(data)

    return JSONResponse(
        status_code=200,
        content={'message': 'Patient deleted successfully'}
    )



# GET Endpoint
# Home


@app.get('/')
def home():
    return {
        'message': 'Patient management system API'
    }


# GET Endpoint
# About


@app.get('/about')
def about():
    return {
        'message': 'Fully functional API to manage your patient records'
    }



# GET Endpoint
# View All Patients


@app.get('/view')
def view():

    data = load_data()

    return data



# GET Endpoint
# View Specific Patient


@app.get('/patient/{patient_id}')
def patient(patient_id: str):

    data = load_data()

    # Check if patient exists
    if patient_id in data:
        return data[patient_id]

    raise HTTPException(
        status_code=404,
        detail='Patient not found'
    )



# GET Endpoint
# Sort Patients


@app.get('/sort')
def sort_patients(
    sort_by: str = Query(
        ...,
        description='Sort by height, weight or bmi'
    ),
    order: str = Query(
        'asc',
        description='Sort in ascending or descending order'
    )
):

    # Valid sorting fields
    valid_fields = ['height', 'weight', 'bmi']

    # Validate sort_by
    if sort_by not in valid_fields:
        raise HTTPException(
            status_code=400,
            detail=f'Invalid field. Select from {valid_fields}'
        )

    # Validate order
    if order not in ['asc', 'desc']:
        raise HTTPException(
            status_code=400,
            detail='Invalid order. Select asc or desc'
        )

    # Load data
    data = load_data()

    # Set sorting order
    sort_order = True if order == 'desc' else False

    # Sort patients
    sorted_data = sorted(
        data.values(),
        key=lambda x: (
            x['weight'] / (x['height'] ** 2)
            if sort_by == 'bmi'
            else x.get(sort_by, 0)
        ),
        reverse=sort_order
    )

    return sorted_data
