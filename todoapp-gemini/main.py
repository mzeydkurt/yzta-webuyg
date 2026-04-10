from starlette import status
from fastapi import Depends, FastAPI, HTTPException, Path
from sqlalchemy.orm import Session
from models import Base, Todo
from database import engine, SessionLocal
from typing import Annotated
from pydantic import BaseModel, Field
from routers.auth import router as auth_router
from routers.todo import router as todo_router

app = FastAPI()
app.include_router(auth_router)
app.include_router(todo_router)

Base.metadata.create_all(bind=engine)

