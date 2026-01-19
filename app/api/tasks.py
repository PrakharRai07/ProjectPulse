from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.deps import get_db
from app.core.dependencies import get_current_user
from app.models.schemas import TaskCreate, TaskRead
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, db: Session = Depends(get_db),current_user=Depends(get_current_user),):
    try:
        return TaskService.create_task(
            db,
            title=task.title,
            description=task.description,
            project_id=task.project_id,
            user_id=current_user.id, 
        )
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )


# @router.get("/project/{project_id}", response_model=List[TaskRead])
# def get_tasks_for_project(project_id: int, db: Session = Depends(get_db),current_user=Depends(get_current_user),):
#     return TaskService.list_tasks_for_project(db, project_id, current_user.id,)
@router.get("/project/{project_id}", response_model=List[TaskRead])
def get_tasks_for_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return TaskService.list_tasks_for_project(
            db,
            project_id,
            current_user.id,
        )
    except ValueError as e:
        if str(e) == "PROJECT_NOT_FOUND":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found",
            )
        if str(e) == "NOT_PROJECT_OWNER":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to view tasks for this project",
            )


@router.put("/{task_id}", response_model=TaskRead)
def mark_task_completed(
    task_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return TaskService.mark_task_completed(
            db,
            task_id=task_id,
            user_id=current_user.id,
        )
    except ValueError as e:
        if str(e) == "TASK_NOT_FOUND":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found",
            )
        if str(e) == "PROJECT_NOT_FOUND":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found",
            )
        if str(e) == "NOT_PROJECT_OWNER":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to modify this task",
            )


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        TaskService.delete_task(
            db,
            task_id=task_id,
            user_id=current_user.id,
        )
    except ValueError as e:
        if str(e) == "TASK_NOT_FOUND":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found",
            )
        if str(e) == "PROJECT_NOT_FOUND":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found",
            )
        if str(e) == "NOT_PROJECT_OWNER":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete this task",
            )
