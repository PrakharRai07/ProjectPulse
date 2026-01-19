from app.db.session import engine
from app.models.base import Base
from app.models.project import Project 
from app.models.task import Task 

# IMPORTANT: import models so SQLAlchemy knows them
from app.models.user import User

def init_db():
    Base.metadata.create_all(bind=engine)
