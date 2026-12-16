import os 

from dotenv import load_dotenv
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import create_engine

load_dotenv()

engine = create_engine(os.environ["DATABASE_URL"])

class Base(DeclarativeBase):
    pass