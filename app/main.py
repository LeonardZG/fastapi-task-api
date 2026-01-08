from fastapi import FastAPI
from app.api.routes import router as api_router

from app.db.database import Base, engine
from app.models import task  

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Task API")
app.include_router(api_router)
