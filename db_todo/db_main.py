from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
import os
from models import TodoModel
from database import SessionLocal,engine
from fastapi import Depends
from sqlalchemy.orm import Session

 
print(os.getenv("Foo"))

app = FastAPI()

TodoModel.metadata.create_all(bind=engine)


class TodoBase(BaseModel):
    title:str
    description: Optional[str]=None
    completed: bool = False


class TodoCreate(TodoBase):
    pass

class TodoUpdate(TodoBase):
    pass

class TodoResponse(TodoBase):
    id : int

    class Config:
        orm_mode = True


def getDb():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()







@app.get('/todos')
async def get_todos(db: Session = Depends(getDb)):
    todos = db.query(TodoModel).all()
    print("Get todods called")
    return todos


@app.get('/todo/{todo_id}')
async def get_todo(todo_id: int, db: Session = Depends(getDb)):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if todo:
        return todo
    return {"error": "Todo not found"}



@app.post("/todo")
async def create_todo(todo: TodoBase, db: Session = Depends(getDb)):
    db_todo = TodoModel(title=todo.title, description=todo.description , completed=todo.completed)
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo 

@app.delete("/todo/{todo_id}")
async def delete_todo(todo_id: int, db : Session = Depends(getDb)):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        return {"error": "Todo not found"}
    db.delete(todo) 
    db.commit()
    return {"message": "Todo deleted successfully"}
