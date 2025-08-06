from typing import Optional
from pydantic import BaseSettings, Field
from functools import lru_cache


class Settings(BaseSettings):
    PROJECT_NAME: str = Field(...,env='PROJECT_NAME')
    VERSION: str = Field(...,env='VERSION')
    
    DATABASE_URL:str = Field(...,env='DATABASE_URL')
    ALGORITHM: str = Field(...,env='ALGORITHM')
    SECRET_KEY: str = Field(...,env='SECRET_KEY')
    
    ADMIN_FIRST_NAME: str = Field(...,env='ADMIN_FIRST_NAME')
    ADMIN_LAST_NAME : str = Field(...,env='ADMIN_LAST_NAME')
    ADMIN_EMAIL: Optional[str] = Field(...,env='ADMIN_EMAIL')
    ADMIN_PASSWORD: Optional[str] = Field(...,env='ADMIN_PASSWORD')
    
    class Config:
        env_file = ".env"
        file_encoding = "uft-8"
        
@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()