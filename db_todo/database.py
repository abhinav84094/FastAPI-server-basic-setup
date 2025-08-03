import os
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

db_url = os.getenv("DATABASE_URL")

engine = create_engine(db_url)

metadata = MetaData()

SessionLocal = sessionmaker( autocommit=False, autoflush=False, bind=engine )

base = declarative_base(metadata=metadata)


