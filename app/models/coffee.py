from datetime import datetime,timezone
from sqlalchemy import Boolean, Column,DateTime,String,Integer,ForeignKey,Enum as SQLEnum
from sqlalchemy.orm import relationship

from app.database import Base

class Coffee(Base):
    __tablename__ = 'coffees'
    
    id = Column(Integer,primary_key=True,index=True)
    name = Column(String,nullable=False)
    description = Column(String,nullable=True)
    is_sold = Column(Boolean,default=False)
    price = Column(Integer,index=True)
    created_at = Column(DateTime,default=datetime.utcnow)
    
     # Foreign Key to the user who created the coffee
    user_id = Column(Integer, ForeignKey('users.id'))
    user = relationship("User", back_populates='coffees')

    # Relationship with orders (many-to-many)
    orders = relationship("Order", secondary='order_items', back_populates='coffees')