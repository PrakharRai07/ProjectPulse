from sqlalchemy.orm import Session

from app.repositories.project_repository import ProjectRepository
from app.repositories.user_repository import UserRepository

class ProjectService:
    @staticmethod
    def create_project(db: Session, name: str, description: str | None, owner_id: int):
        # Business rule: owner must exist
        owner = UserRepository.get_by_id(db, owner_id)
        if not owner:
            raise ValueError("OWNER_NOT_FOUND")

        project = ProjectRepository.create(db, name, description, owner_id)
        db.commit()
        db.refresh(project)
        return project

    @staticmethod
    def list_projects_for_user(db: Session, owner_id: int):
        return ProjectRepository.get_by_owner(db, owner_id)
