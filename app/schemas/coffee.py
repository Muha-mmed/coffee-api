from datetime import datetime
from typing import Optional

from pydantic import BaseModel

class CoffeeResponseSchema(BaseModel):
    id: int
    name:str
    description: str
    price: float
    is_sold: bool
    created_at: datetime
    
class CoffeeCreateSchema(BaseModel):
    name:str
    description: Optional[str]
    price: float
    is_sold: Optional[bool] = False
    created_at: datetime = datetime.utcnow
    
class CoffeeUpdateSchema(BaseModel):
    name: Optional[str]
    description: Optional[str]
    price: Optional[float]
    is_sold: Optional[bool]