from app.database import Base, engine 
from app.models.issue import Issue
from app.models.repo import Repo

Base.metadata.create_all(engine)
print("Tables created!")