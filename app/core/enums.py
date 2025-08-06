from enum import Enum

class UserRole(str,Enum):
    CUSTOMER = 'customer'
    ADMIN = 'admin'
    
class CoffeeSize(str, Enum):
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"
    
class ORDER_STATUS(str,Enum):
    PENDING = "pending"
    ON_GOING = "on_going"
    CANCEL = "cancel"
    DELIVERED = "delivered"