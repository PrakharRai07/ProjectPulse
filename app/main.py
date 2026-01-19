# from fastapi import FastAPI, Depends, HTTPException, status
# from sqlalchemy.orm import Session
# from sqlalchemy.exc import IntegrityError

# from app.db.init_db import init_db
# from app.db.deps import get_db
# from app.models.user import User
# from app.models.schemas import UserCreate, UserRead

# from typing import List


# app = FastAPI(title="ProjectPulse")

# @app.on_event("startup")
# def on_startup():
#     init_db()

# # @app.post("/users")
# # def create_user(user: UserCreate, db: Session = Depends(get_db)):
# #     db_user = User(email=user.email)
# #     db.add(db_user)
# #     db.commit()
# #     db.refresh(db_user)
# #     return {"id": db_user.id, "email": db_user.email}

# @app.post("/users", status_code=status.HTTP_201_CREATED)
# def create_user(user: UserCreate, db: Session = Depends(get_db)):
#     db_user = User(email=user.email)
#     db.add(db_user)

#     try:
#         db.commit()
#         db.refresh(db_user)
#     except IntegrityError:
#         db.rollback()
#         raise HTTPException(
#             status_code=status.HTTP_409_CONFLICT,
#             detail="Email already exists"
#         )

#     return {"id": db_user.id, "email": db_user.email}



# @app.get("/users", response_model=List[UserRead])
# def get_users(db: Session = Depends(get_db)):
#     users = db.query(User).all()
#     return users

# @app.get("/")
# def health():
#     return {"status": "ok"}

from fastapi import FastAPI
from app.db.init_db import init_db
from app.api.users import router as users_router
from app.api.projects import router as projects_router
from app.api.tasks import router as tasks_router
from app.api.auth import router as auth_router

app = FastAPI(title="ProjectPulse")

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(users_router)
app.include_router(projects_router)
app.include_router(tasks_router)
app.include_router(auth_router)

@app.get("/")
def health():
    return {"status": "ok"}
