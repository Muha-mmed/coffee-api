from datetime import datetime
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.coffee import Coffee
from app.models.order import Order, OrderItem,OrderItemCreate
from app.models.user import User
from app.schemas.order import OrderCreate, OrderItemCreate, OrderUpdate


def list_orders(user:User,db:Session):
    order = db.query(Order).filter_by(user_id = user.id).all()
    for item in order.order_items.coffee:
        item.price

def create_order_svc(user:User,order_data:OrderCreate,db:Session):
    # Create the Order
    order = Order(user_id=user.id, created_at=datetime.utcnow())
    db.add(order)
    db.flush()  # To get order.id for FK
    
    for item in order_data.order_items:
        coffee = db.query(Coffee).filter(Coffee.id == item.coffee_id).first()
        if not coffee:
            raise HTTPException(status_code=404, detail=f"Coffee with ID {item.coffee_id} not found")
        order_items = OrderItem(
            order_id=order.id,
            coffee_id= item.coffee_id,
            quantity= item.quantity,
            size=item.size,
            with_milk=item.with_milk,
            sugar=item.sugar
        )
        db.add(order_items)
    db.commit()
    db.refresh(order)
    return {"message": "Order created successfully", "order_id": order.id}    

def update_order_svc(user: User, order_id: int, order_data: OrderUpdate, db: Session):
    order = db.query(Order).filter_by(id=order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail=f"Order with ID {order_id} not found")
    if not order.user_id == user.id or not user.role == "admin":
        raise HTTPException(status_code=403, detail=f"Order with ID {order_id} does not belong to {user.last_name}")

    existing_items = {item.coffee_id: item for item in order.order_items}
    incoming_items = {item.coffee_id: item for item in (order_data.order_items or [])}

    try:
        # Remove items not in new data
        for coffee_id in set(existing_items.keys()) - set(incoming_items.keys()):
            db.delete(existing_items[coffee_id])

        # Update or add items
        for coffee_id, item_data in incoming_items.items():
            if coffee_id in existing_items:
                # Update existing item
                order_item = existing_items[coffee_id]
                for key, value in item_data.model_dump(exclude_unset=True).items():
                    setattr(order_item, key, value)
            else:
                # New item
                coffee = db.query(Coffee).filter_by(id=coffee_id).first()
                if not coffee:
                    raise HTTPException(status_code=404, detail=f"Coffee ID {coffee_id} not found")
                new_item = OrderItem(
                    order_id=order.id,
                    coffee_id=coffee_id,
                    quantity=item_data.quantity,
                    size=item_data.size,
                    with_milk=item_data.with_milk,
                    sugar=item_data.sugar
                )
                db.add(new_item)

        db.commit()
        db.refresh(order)
        return {
            "message": "Order updated successfully",
            "order_id": order.id,
            "user_id": order.user_id,
            "order_items": [
                {
                    "coffee_id": item.coffee_id,
                    "quantity": item.quantity,
                    "size": item.size,
                    "with_milk": item.with_milk,
                    "sugar": item.sugar
                }
                for item in order.order_items
            ]
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))


def delete_order_svc(user:User,order_id:int,db:Session):
    order = db.query(Order).filter_by(id=order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail=f"Order with ID {order.id} not found")
    if not user.id == order.user_id:
        raise HTTPException(status_code=403, detail=f"Order with ID {order.id} does not belong to {user.last_name}")
    db.delete(order)
    db.commit()
    
def cancel_order_svc(user:User,order_id:int,db:Session):
    try:
        order = db.query(Order).filter_by(id=order_id).first()
        if not order.user_id == user.id or not user.role == "admin":
            raise HTTPException(status_code=403, detail=f"Order with ID {order.id} does not belong to you")
        order.status = "cancel"
        db.commit()
        db.refresh(order)
        return {"message": "order is canceled"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))