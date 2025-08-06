from datetime import datetime,timezone
from sqlalchemy import Boolean, Column,DateTime,Integer,ForeignKey,Enum as SQLEnum
from sqlalchemy.orm import relationship

from app.database import Base
from app.core.enums import ORDER_STATUS, CoffeeSize

# Association Table for Many-to-Many between Order and Coffee
class OrderItem(Base):
    __tablename__ = 'order_items'

    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey('orders.id'))
    coffee_id = Column(Integer, ForeignKey('coffees.id'))

    quantity = Column(Integer, default=1)
    size = Column(SQLEnum(CoffeeSize), default=CoffeeSize.MEDIUM)
    with_milk = Column(Boolean, default=False)
    sugar = Column(Integer, default=0)  # 0 to 3
    status = Column(SQLEnum(ORDER_STATUS),default=ORDER_STATUS.PENDING)

    order = relationship("Order", back_populates="order_items")
    coffee = relationship("Coffee")
    
class Order(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    user_id = Column(Integer, ForeignKey('users.id'))
    user = relationship("User", back_populates='orders')

    # One-to-many with OrderItem
    order_items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")
