import random
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.coffee import Coffee
from app.models.user import User
from app.schemas.coffee import CoffeeCreateSchema, CoffeeUpdateSchema

def get_coffee_by_name_svc(name:str,db:Session):
    return db.query(Coffee).filter_by(name=name).first()

def get_coffee_by_id(id:int,db:Session):
    return db.query(Coffee).filter_by(id=id).first()

def popular_coffee_svc(db:Session):
    return db.query(Coffee).limit(6).all()

def get_all_coffee_svc(db:Session):
    coffee = db.query(Coffee).all()
    if coffee == []:
        return {"message": "Coffee empty add some"}
    return coffee

def coffee_create_svc(admin:User,coffee_data:CoffeeCreateSchema,db:Session):
    try:
        coffee = Coffee(
        name = coffee_data.name,
        description = coffee_data.description,
        price = coffee_data.price,
        is_sold = coffee_data.is_sold
        ) 
        db.add(coffee)
        db.commit()
        db.refresh(coffee)
        return {"message": "Success"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))
    
def coffee_update_svc(admin:User,coffee_data:CoffeeUpdateSchema,coffee_id:int,db:Session):
    try:
        coffee = get_coffee_by_id(id=coffee_id,db=db)
        update_coffee = coffee_data.model_dump_json(exclude_unset=True)
        
        try:
            for key,value in update_coffee:
                setattr(coffee,key,value)
                db.commit()
                return {"message": "Update Successful"}
        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=500,detail=str(e))
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))
    
def coffee_delete_svc(admin:User,coffee_id:int,db:Session):
    try: 
        coffee = get_coffee_by_id(id=coffee_id,db=db)
        db.delete(coffee)
        db.commit()
        return None
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))