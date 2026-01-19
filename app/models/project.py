from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.models.base import Base

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String)

    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # owner = relationship("User", backref="projects")
    owner = relationship("User", back_populates="projects")
    tasks = relationship("Task", back_populates="project")
