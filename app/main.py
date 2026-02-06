from fastapi import FastAPI
from app.database import engine
from app.models import user, order, billing
from app.database import Base

app = FastAPI()

Base.metadata.create_all(bind=engine)
