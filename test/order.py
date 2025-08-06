import pytest
from sqlalchemy.orm import Session
from app.services.order import update_order_svc
from app.models import User, Order, Coffee, OrderItem
from app.schemas.order import OrderUpdate, OrderItemUpdate
from app.core.enums import CoffeeSize

def test_update_order_add_remove_update_items(test_db: Session, test_user: User):
    # Setup - Create coffees and an order with one item
    coffee1 = Coffee(name="Espresso", price=3, user_id=test_user.id)
    coffee2 = Coffee(name="Latte", price=4, user_id=test_user.id)
    coffee3 = Coffee(name="Cappuccino", price=5, user_id=test_user.id)
    test_db.add_all([coffee1, coffee2, coffee3])
    test_db.commit()

    order = Order(user_id=test_user.id)
    test_db.add(order)
    test_db.commit()

    order_item = OrderItem(
        order_id=order.id,
        coffee_id=coffee1.id,
        quantity=1,
        size=CoffeeSize.small,
        with_milk=False,
        sugar=0
    )
    test_db.add(order_item)
    test_db.commit()

    # Prepare update: remove coffee1, add coffee2 and coffee3
    update_data = OrderUpdate(order_items=[
        OrderItemUpdate(coffee_id=coffee2.id, quantity=2, size=CoffeeSize.medium, with_milk=True, sugar=1),
        OrderItemUpdate(coffee_id=coffee3.id, quantity=1, size=CoffeeSize.large, with_milk=False, sugar=2),
    ])

    # Act
    response = update_order_svc(test_user, order.id, update_data, test_db)

    # Assert
    assert response["message"] == "Order updated successfully"
    assert response["order_id"] == order.id
    assert len(response["order_items"]) == 2
    assert all(item["coffee_id"] in [coffee2.id, coffee3.id] for item in response["order_items"])
