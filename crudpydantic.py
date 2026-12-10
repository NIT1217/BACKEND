from pydantic import BaseModel,Field
from typing import Annotated,Optional


class Employee(BaseModel):
    id:Annotated[int,Field(...,gt=0,lt=1000 , description='this is age')]
    name:Annotated[str,Field(...,min_length=3,max_length=39)] 
    department :Annotated[str,Field(...,min_length=2,max_length=100)] 
    age:Annotated[int, Field(..., gt=10,lt=30)]
    sex: Optional[str] = Field(default=None,description="Tell me your sex")
    
    
    
    
 