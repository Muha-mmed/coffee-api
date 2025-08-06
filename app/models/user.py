from datetime import datetime,timezone
from sqlalchemy import Boolean, Column,DateTime,String,Integer,ForeignKey,Enum as SQLEnum
from sqlalchemy.orm import relationship

from app.core.enums import UserRole
from app.database import Base

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer,primary_key=True,index=True)
    first_name = Column(String,nullable=False)
    last_name = Column(String,nullable=False)
    email = Column(String,nullable=False,index=True)
    password = Column(String,nullable=False)
    is_active = Column(Boolean,default=True)
    role = Column(SQLEnum(UserRole),default=UserRole.CUSTOMER)
    created_at = Column(DateTime,default=datetime.utcnow)
    
     # Relationships
    coffees = relationship("Coffee", back_populates='user')
    orders = relationship("Order", back_populates='user')