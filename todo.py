from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

todos = []

class Todo(BaseModel):
    id:int
    title:str
    description: Optional[str]=None


@app.get('/toods')
async def get_todos():
    return todos

@app.get('/todo/{todo_id}')
async def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return {"error": "Todo not found"}


@app.post("/todo")
async def create_todo(todo: Todo):
    todos.append(todo)
    return todos[-1]

@app.delete("/todo/{todo_id}")
async def delete_todo(todo_id: int):
    for todo in todos :
        if(todo_id == todo.id):
            todos.remove(todo)
            return {"message":f"Todo {todo_id} delted successfully"} 
    return {"message": "Todo deleted successfully"}


