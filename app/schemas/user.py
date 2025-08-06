from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr

class UserCreateSchems(BaseModel):
    first_name:str
    last_name:str
    email: EmailStr
    password:str
    created_at: datetime = datetime.utcnow()
    
class UserResponseSchema(BaseModel):
    id:int
    first_name:str
    last_name:str
    email: str
    role:str
    is_active:bool
    
    class Config:
        orm_model = True
    
class UserUpdateSchema(BaseModel):
    name: Optional[str]
    email: Optional[EmailStr]
    
