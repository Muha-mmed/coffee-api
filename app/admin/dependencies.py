from fastapi import HTTPException
from app.admin.schema import EditAdminDetails
from app.core.enums import UserRole

from sqlalchemy.orm import Session

from app.models.user import User
from app.config import settings
from app.core import hash_pwd


def create_admin_if_not_exist(db:Session):
    admin = db.query(User).filter_by(email=settings.ADMIN_EMAIL).first()
    if not admin:
        new_admin = User(
            role = UserRole.ADMIN,
            first_name = settings.ADMIN_FIRST_NAME,
            last_name = settings.ADMIN_LAST_NAME,
            email = settings.ADMIN_EMAIL,
            password = hash_pwd(settings.ADMIN_PASSWORD)      
        )
        db.add(new_admin)
        db.commit()
        db.refresh(new_admin)
    return None

def change_admin_password(new_pwd:str,user:User,db:Session): 
    new_admin_psw = User(
            password = hash_pwd(new_pwd)      
        )
    db.add(new_admin_psw)
    db.commit()
    db.refresh(new_admin_psw)
    
def edit_admin_profile(new_data:EditAdminDetails,user:User,db:Session):
    user = db.query(User).filter_by(email = user.email).first()
    update_admin = new_data.model_dump_json(exclude_unset=True)
    
    try:
        for key, value in update_admin.items():
            setattr(user,key,value)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))
