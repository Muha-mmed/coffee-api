from fastapi import FastAPI

from app.database import engine,Base,sessionLocal
from app.config import settings
from app.routes.user import user_router
from app.admin.dependencies import create_admin_if_not_exist

app = FastAPI(title=settings.PROJECT_NAME,version=settings.VERSION)

app.include_router(user_router)

Base.metadata.create_all(bind=engine)

@app.on_event("startup")
def startup_event():
    db = sessionLocal()
    try:
        create_admin_if_not_exist(db)
    finally:
        db.close()