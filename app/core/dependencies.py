from fastapi import Depends, HTTPException, Request
from jose import jwt,JWTError

from app.config import settings
from app.database import get_db

from sqlalchemy.orm import Session

from datetime import datetime,timedelta

from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials,OAuth2PasswordBearer

from app.models.user import User

from passlib.context import CryptContext

oauth_schema = OAuth2PasswordBearer(tokenUrl="/token")
hash_context = CryptContext(schemes=["bcrypt"], deprecated = 'auto')

def hash_pwd(plain_pwd):
    return hash_context.hash(plain_pwd)
    
def verify_pwd(plain_pwd,hash_pwd):
    return hash_context.verify(plain_pwd,hash_pwd)

def create_access_token(data:dict, expires_delta: timedelta=None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(hours=30))
    to_encode.update({"exp": expire,
                      "iat": datetime.utcnow(),
                      "sub": str(data.get("sub")) 
                    })
    encode_jwt = jwt.encode(to_encode,settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    return encode_jwt

class JWTBearer(HTTPBearer):
    def __init__(self, *, bearerFormat = None, scheme_name = None, description = None, auto_error = True):
        super(self,JWTBearer).__init__(bearerFormat=bearerFormat, scheme_name=scheme_name, description=description, auto_error=auto_error)
        
    async def __call__(self, request:Request):
        credientials: HTTPAuthorizationCredentials = await super(self,JWTBearer).__call__(request)
        if credientials:
            if not credientials.schema == 'Bearer':
                raise HTTPException(
                    status_code=402,
                    detail="Invalid authentication scheme"
                )
            if not self.verify_token(credientials.credentials):
                raise HTTPException(
                    status_code=403,
                    detail="invalid or expired token"
                )
            return credientials.credentials
        else:
            raise HTTPException(status_code=403, detail="Invalid authorization code.")
                
    def verify_token(self,token:str):
        try:
            payload = jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
            return payload
        except JWTError:
            return False
        
def get_current_user(db:Session=Depends(get_db),token:str=Depends(oauth_schema)):
    credentials_exception = HTTPException(
        status_code=401,
        detail= "Could not validate credentials",
        headers= {"WWW-Authenticate": "Bearer"}
    )
    try:
       payload = jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
       email = payload.get("sub")
       if not email:
           raise credentials_exception
       
       user = db.query(User).filter_by(email=email).first()
       if not user:
           raise credentials_exception
       return user     
    except JWTError:
       return credentials_exception
   
def RoleChecker(allowed_roles:list[str]):
    async def checker(user:User=Depends(get_current_user)) -> User:
        if user.role not in allowed_roles or user.is_active == False:
            raise HTTPException(
                status_code=403,
                detail="You don't have permission to access this resource"
            )
        return user
    return checker 