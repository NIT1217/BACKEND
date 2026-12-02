from fastapi import FastAPI,Path,Query,HTTPException
import json

app = FastAPI()

def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data


@app.get("/")
def home():
    return {'message': 'Patient management system API'}



@app.get('/about')
def about():
    return {'message': 'Fully functional API to manage your patient records'}



@app.get('/view')
def view():
    data = load_data()
    return data




#PATH parametrization:


@app.get('/patient/{patient_id}')
def patient(patient_id: str):
    data=load_data()
    if(patient_id in data):
        return data[patient_id]
    return {'error'}



app.get('/sort')
def sort_patients(
    sort_by: str = Query(..., description='Sort on basis of height, weight and bmi'),
    order: str = Query('asc', description='Sort in ascending or descending order')):
    
    valid_fields = ['height', 'weight', 'bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f"Invalid field selected from {valid_fields}")
    
    if order not in ['asc', 'desc']:
        raise HTTPException( status_code=400,detail='Invalid order. Select asc or desc')

    data = load_data()

    sort_order = True if order == 'desc' else False

    sorted_data = sorted(data.values(),key=lambda x: x.get(sort_by, 0),reverse=sort_order)

    return sorted_data

    
        



