from typing import List, Optional
from pydantic import BaseModel

from app.core.enums import CoffeeSize

class OrderItemOut(BaseModel):
    coffee_id: int
    quantity: int
    size: CoffeeSize
    with_milk: bool
    sugar: int

    class Config:
        orm_mode = True

class OrderResponse(BaseModel):
    id: int
    user_id: int
    order_items: List[OrderItemOut]

    class Config:
        orm_mode = True
        
        
class OrderItemCreate(BaseModel):
    coffee_id: int
    quantity: int
    size: CoffeeSize
    with_milk: bool
    sugar: int  # 0–3
    
class OrderCreate(BaseModel):
    user_id: int
    order_items: List[OrderItemCreate]
    
class OrderItemUpdate(BaseModel):
    coffee_id: Optional[int]
    quantity: Optional[int]
    size: Optional[CoffeeSize]
    with_milk: Optional[bool]
    sugar: Optional[int]  # 0–3
    
class OrderUpdate(BaseModel):
    user_id: Optional[int]
    order_items: Optional[List[OrderItemUpdate]]