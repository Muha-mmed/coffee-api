from fastapi import APIRouter,Depends

from sqlalchemy.orm import Session

from app.core.dependencies import create_access_token
from app.database import get_db
from app.services.user import authenticate_user_svc, create_user_svc,activate_or_deactivate_user_svc
from app.schemas import CreateUserSchema


user_router = APIRouter(prefix="/auth",tags=["Authentication"])


@user_router("/sign-up")
def sign_up_user(first_name:str,last_name:str,email:str, password:str,db:Session=Depends(get_db)):
    user_data = CreateUserSchema(first_name=first_name,last_name=last_name,email=email,password=password)
    create_user_svc(user_data,db)
    access_token = create_access_token({"sub":email})
    return access_token

@user_router("/login")
def authenticate_user(email:str, password:str,db:Session=Depends(get_db)):
    authenticate_user_svc(email=email,password=password,db=db)
    access_token = create_access_token({"sub":email})
    return access_token

@user_router("/")
def activate_or_deactivate_user():
    ...