from typing import Optional
from fastapi import APIRouter,Depends

from app.core.dependencies import JWTBearer, RoleChecker
from app.database import get_db
from app.models.user import User
from app.schemas.coffee import CoffeeCreateSchema, CoffeeResponseSchema, CoffeeUpdateSchema
from app.services.coffee import coffee_create_svc, coffee_delete_svc, coffee_update_svc, get_all_coffee_svc,get_coffee_by_name_svc

from sqlalchemy.orm import Session

coffee_router = APIRouter(prefix="/coffee",tags=["Coffee"])

@coffee_router.get("/",response_model=CoffeeResponseSchema)
def get_all_coffee(db:Session=Depends(get_db)):
    return get_all_coffee_svc(db=db)
    
    
@coffee_router.post("/create",dependencies=[Depends(JWTBearer())])
def create_coffee(
                    name:str,
                    description: Optional[str],
                    price: float,
                    admin:User=Depends(RoleChecker(["admin"])),
                    db:Session=Depends(get_db)
    ):
    
    coffee_data = CoffeeCreateSchema(
                        name = name,
                        description = description,
                        price = price
                )
    return coffee_create_svc(admin=admin,coffee_data=coffee_data,db=db)


@coffee_router.patch("/update/{coffee_id}",dependencies=[Depends(JWTBearer())])
def update_coffee(
                    name:Optional[str],
                    description: Optional[str],
                    price: Optional[float],
                    coffee_id: int,
                    admin:User=Depends(RoleChecker(["admin"])),
                    db:Session=Depends(get_db)
    ):    
    
    coffee_data = CoffeeUpdateSchema(
                        name = name,
                        description = description,
                        price = price
                )
    return coffee_update_svc(admin=admin,coffee_id=coffee_id,coffee_data=coffee_data,db=db)


@coffee_router.post("/search",dependencies=[Depends(JWTBearer())])
def search_coffee_by_name(name:str,db:Session=Depends(get_db)):
    return get_coffee_by_name_svc(name=name,db=db)


@coffee_router.delete("/delete/{coffee_id}")
def delete_coffee(
                    coffee_id: int,
                    admin:User=Depends(RoleChecker(["admin"])),
                    db:Session=Depends(get_db)
    ):
    
    return coffee_delete_svc(admin=admin,coffee_id=coffee_id,db=db)