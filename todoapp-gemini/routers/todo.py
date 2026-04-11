from fastapi.responses import RedirectResponse
from starlette import status
from fastapi import APIRouter, Depends, FastAPI, HTTPException, Path, Request
from sqlalchemy.orm import Session
from ..models import Base, Todo
from ..database import engine, SessionLocal
from typing import Annotated
from pydantic import BaseModel, Field
from routers.auth import get_current_user
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
import google.generativeai as genai
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
import markdown
from bs4 import BeautifulSoup


router = APIRouter(
    prefix="/todo",
    tags=["todo"])

templates = Jinja2Templates(directory="app/templates")


class TodoRequest(BaseModel):
    title: str = Field(min_length=3)
    description: str = Field(min_length=3, max_length=1000)
    priority: int = Field(gt=0, lt=6)
    complete: bool = False


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

def reditect_to_login():
    redirect_response = RedirectResponse(url="/auth/login-page", status_code=status.HTTP_302_FOUND)
    redirect_response.delete_cookie(key="access_token")
    return redirect_response

@router.get("/todo-page")
async def render_todo_page(request : Request, db : db_dependency):
    try:
        user = await get_current_user(request.cookies.get("access_token"))
        if user is None:
            return reditect_to_login()
        todos = db.query(Todo).filter(Todo.owner_id == user.get("id")).all()
        return templates.TemplateResponse("todo.html", {"request": request, "todos": todos, "user": user})
    except:
        return reditect_to_login()

@router.get("/add-todo-page")
async def render_add_todo_page(request : Request):
    try:
        user = await get_current_user(request.cookies.get("access_token"))
        if user is None:
            return reditect_to_login()
        return templates.TemplateResponse("add-todo.html", {"request": request, "user": user})
    except:
        return reditect_to_login()
    
@router.get("/edit-todo-page/{todo_id}")
async def render_edit_todo_page(request : Request, db : db_dependency, todo_id : int):
    try:
        user = await get_current_user(request.cookies.get("access_token"))
        if user is None:
            return reditect_to_login()
        todo = db.query(Todo).filter(Todo.id == todo_id).filter(Todo.owner_id == user.get("id")).first()
        return templates.TemplateResponse("edit-todo.html", {"request": request, "todo": todo, "user": user})
    except:
        return reditect_to_login()

@router.get("/")
async def read_all(user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return db.query(Todo).filter(Todo.owner_id == user.get("id")).all()


@router.get("/todo/{todo_id}",status_code=status.HTTP_200_OK)
async def read_by_id(user: user_dependency, db: db_dependency, todo_id : int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401, detail="Unauthorized")
    todo = db.query(Todo).filter(Todo.id == todo_id).filter(Todo.owner_id == user.get("id")).first()
    if todo is not None:
        return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@router.post("/todo", status_code=status.HTTP_201_CREATED)
async def create_todo(user: user_dependency, db: db_dependency, todo_request: TodoRequest):
    if user is None:
        raise HTTPException(status_code=401, detail="Unauthorized")
    todo =Todo(**todo_request.dict(), owner_id = user.get("id"))
    todo.description = create_todo_with_gemini(todo.description)
    db.add(todo)
    db.commit()

@router.put("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_todo(user: user_dependency, db: db_dependency, todo_request: TodoRequest, todo_id : int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401, detail="Unauthorized")
    todo = db.query(Todo).filter(Todo.id == todo_id).filter(Todo.owner_id == user.get("id")).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    todo.title = todo_request.title
    todo.description = todo_request.description
    todo.priority = todo_request.priority
    todo.complete = todo_request.complete

    db.add(todo)
    db.commit()

@router.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user: user_dependency, db: db_dependency, todo_id : int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401, detail="Unauthorized")
    todo = db.query(Todo).filter(Todo.id == todo_id).filter(Todo.owner_id == user.get("id")).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    #db_dependency.query(Todo).filter(Todo.id == todo_id).delete()
    db.delete(todo)
    db.commit()

def markdown_to_test(markdown_string: str):
    html = markdown.markdown(markdown_string)
    soup = BeautifulSoup(html, features="html.parser")
    text = soup.get_text()
    return text



def create_todo_with_gemini(todo_string : str):
    load_dotenv()
    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5)
    response =llm.invoke(
        [
            SystemMessage(content="You are a helpful assistant. When given a short todo item, create a longer and comprehensive description of that todo item, breaking it down into potential steps, goals, and considerations."),
            HumanMessage(content=todo_string),
        ]
    )
    return markdown_to_test(response.content)
