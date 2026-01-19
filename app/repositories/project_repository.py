from sqlalchemy.orm import Session
from app.models.project import Project

class ProjectRepository:
    @staticmethod
    def create(db: Session, name: str, description: str | None, owner_id: int) -> Project:
        project = Project(
            name=name,
            description=description,
            owner_id=owner_id
        )
        db.add(project)
        return project

    @staticmethod
    def get_by_owner(db: Session, owner_id: int) -> list[Project]:
        return db.query(Project).filter(Project.owner_id == owner_id).all()
    
    @staticmethod
    def get_by_id(db: Session, project_id: int) -> Project | None:
        return db.query(Project).filter(Project.id == project_id).first()
