from sqlalchemy import Column, Integer, String, Boolean
from database import base


class TodoModel(base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(30), index= True)
    description = Column(String(255), index=True, nullable=True)
    completed = Column(Boolean, index=True, default=False)


