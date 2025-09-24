from fastapi import FastAPI

from app.routes import judges
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base

app = FastAPI()
app.include_router(judges.router)

SQLALCHEMY_DATABASE_URL = "sqlite:///.test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args = {"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)