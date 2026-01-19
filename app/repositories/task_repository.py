from sqlalchemy.orm import Session
from app.models.task import Task

class TaskRepository:
    @staticmethod
    def create(
        db: Session,
        title: str,
        description: str | None,
        project_id: int
    ) -> Task:
        task = Task(
            title=title,
            description=description,
            project_id=project_id
        )
        db.add(task)
        return task

    @staticmethod
    def get_by_project(db: Session, project_id: int) -> list[Task]:
        return db.query(Task).filter(Task.project_id == project_id).all()
    
    @staticmethod
    def get_by_id(db: Session, task_id: int) -> Task | None:
        return db.query(Task).filter(Task.id == task_id).first()
    
    @staticmethod
    def delete(db: Session, task: Task):
        db.delete(task)