from typing import Optional
from pydantic import BaseModel, EmailStr

class EditAdminDetails(BaseModel):
    email : Optional[EmailStr]
    first_name : Optional[str]
    last_name : Optional[str]
    is_active : Optional[str]