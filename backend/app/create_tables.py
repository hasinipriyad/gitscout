from app.database import Base, engine 
from app.models.issue import Issue 

Base.metadata.create_all(engine)
print("Tables created!")