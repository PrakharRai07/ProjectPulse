from sqlalchemy.orm import Session

from app.repositories.task_repository import TaskRepository
from app.repositories.project_repository import ProjectRepository

class TaskService:
    @staticmethod
    def create_task(db: Session, title, description, project_id, user_id):
        project = ProjectRepository.get_by_id(db, project_id)

        if not project:
            raise ValueError("PROJECT_NOT_FOUND")

        if project.owner_id != user_id:
            raise ValueError("NOT_PROJECT_OWNER")

        task = TaskRepository.create(db, title, description, project_id)
        db.commit()
        db.refresh(task)
        return task

    @staticmethod
    def list_tasks_for_project(db: Session, project_id: int, user_id: int):
        project = ProjectRepository.get_by_id(db, project_id)

        if not project:
            raise ValueError("PROJECT_NOT_FOUND")

        if project.owner_id != user_id:
            raise ValueError("NOT_PROJECT_OWNER")

        return TaskRepository.get_by_project(db, project_id)
    
    @staticmethod
    def mark_task_completed(db: Session, task_id: int, user_id: int):
        task = TaskRepository.get_by_id(db, task_id)

        if not task:
            raise ValueError("TASK_NOT_FOUND")

        project = ProjectRepository.get_by_id(db, task.project_id)

        if not project:
            raise ValueError("PROJECT_NOT_FOUND")

        if project.owner_id != user_id:
            raise ValueError("NOT_PROJECT_OWNER")

        task.is_completed = True
        db.commit()
        db.refresh(task)
        return task


    @staticmethod
    def delete_task(db: Session, task_id: int, user_id: int):
        task = TaskRepository.get_by_id(db, task_id)

        if not task:
            raise ValueError("TASK_NOT_FOUND")

        project = ProjectRepository.get_by_id(db, task.project_id)

        if not project:
            raise ValueError("PROJECT_NOT_FOUND")

        if project.owner_id != user_id:
            raise ValueError("NOT_PROJECT_OWNER")

        TaskRepository.delete(db, task)
        db.commit()