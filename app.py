from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()


class User(BaseModel):
    id:int
    name:str
    

@app.get('/')
def home():
    return {'message': "hello FastAPI!"}

@app.get('/user')
def get_user():
    return User(id=1,name='nitish')





