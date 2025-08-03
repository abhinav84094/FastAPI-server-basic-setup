from fastapi import FastAPI
from pydantic import BaseModel


class Custom(BaseModel):
    name: str
    age: int

app = FastAPI()

@app.get("/ping")
async def root():
    return {"message": "Hello, World! --> PING"}


@app.get("/")
async def root():
    return { "message" : "Welcome to the FastAPI Project!" }


@app.get("/blogs/{blog_id}")
async def get_blog(blog_id: int,  q:str=None, name:str=''):
    print(q, name)
    return {"blog_id": blog_id}



@app.post("/blogs/{blog_id}")
async def get_blog(blog_id: int, request_body: Custom , q:str=None, name:str=''):
    print(request_body)
    print(q, name)
    return {"blog_id": blog_id, "message": request_body}




# uvicorn main:app --reload
# To run the application, use the command below in your terminal: