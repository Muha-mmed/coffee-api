from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

from app.config import settings

Base = declarative_base()

DATABASE_URL = settings.DATABASE_URL

engine = create_engine(url=DATABASE_URL,echo=True,)

sessionLocal = sessionmaker(bind=engine,autoflush=False,autocommit=False)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()