from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.deps import get_db
from app.core.dependencies import get_current_user
from app.models.schemas import ProjectCreate, ProjectRead
from app.services.project_service import ProjectService

router = APIRouter(prefix="/projects", tags=["Projects"])


@router.post("", response_model=ProjectRead, status_code=status.HTTP_201_CREATED)
def create_project(project: ProjectCreate, db: Session = Depends(get_db),current_user=Depends(get_current_user),):
    try:
        return ProjectService.create_project(
            db,
            name=project.name,
            description=project.description,
            # owner_id=project.owner_id
            owner_id=current_user.id,
        )
    except ValueError as e:
        if str(e) == "OWNER_NOT_FOUND":
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Owner (user) not found"
            )


@router.get("/user/{user_id}", response_model=List[ProjectRead])
def get_projects_for_user(user_id: int, db: Session = Depends(get_db)):
    return ProjectService.list_projects_for_user(db, user_id)

@router.get("", response_model=List[ProjectRead])
def my_projects(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return ProjectService.list_projects_for_user(db, current_user.id)
