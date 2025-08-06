
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import hash_pwd, verify_pwd
from app.models.user import User
from app.schemas.user import UserCreateSchems

def get_user(email:str,db:Session):
    return db.query(User).filter_by(email=email).first()


def create_user_svc(user_data:UserCreateSchems,db:Session):
    try:
        new_user = User(
        first_name = user_data.first_name,
        last_name = user_data.last_name,
        name = user_data.name,
        email = user_data.email,
        password = hash_pwd(user_data.password)
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))

def authenticate_user_svc(email:str,password:str,db:Session):
    user = db.query(User).filter_by(email=email).first()
    if not user or not verify_pwd(password,user.password):
        raise HTTPException(status_code=400,detail="User email or password is not correct")
    return user

def activate_or_deactivate_user_svc(current_user:User,db:Session):
    try:
        user = get_user(email=current_user.email,db=db)
        user.is_active != user.is_active
        db.commit()
        return {"message": "user is active changed"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))