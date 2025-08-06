from fastapi import APIRouter,Depends

from app.core.dependencies import RoleChecker,JWTBearer
from app.database import get_db
from app.models.user import User
from app.schemas.order import OrderCreate,OrderUpdate
from sqlalchemy.orm import Session

from app.services.order import cancel_order_svc, create_order_svc,update_order_svc,delete_order_svc,list_orders


order_router = APIRouter(prefix="/order",tags=["Order"])

@order_router.get("/",status_code=201)
def orders(user:User=Depends(RoleChecker(["customer","admin"])),db:Session=Depends(get_db)):
    return list_orders(user=user,db=db)

@order_router.post("/create",status_code=201,dependencies=[Depends(JWTBearer())])
def create_order(order_data:OrderCreate,user:User=Depends(RoleChecker(["customer"])),db:Session=Depends(get_db)):
    return create_order_svc(user=user,order_data=order_data,db=db)

@order_router.patch("/update",dependencies=[Depends(JWTBearer())])
def update_order(order_id:int,order_data:OrderUpdate,user:User=Depends(RoleChecker(["admin"])),db:Session=Depends(get_db)):
    return update_order_svc(user=user,order_id=order_id,order_data=order_data,db=db)

@order_router.delete("/delete",dependencies=[Depends(JWTBearer())])
def delete_order(order_id:int,user:User=Depends(RoleChecker(["admin"])),db:Session=Depends(get_db)):
    return delete_order_svc(user=user,order_id=order_id,db=db)

@order_router.post("/cancel",dependencies=[Depends(JWTBearer())])
def cancel_order(order_id:int,user:User=Depends(RoleChecker["user","admin"]),db:Session=Depends(get_db)):
    return cancel_order_svc()