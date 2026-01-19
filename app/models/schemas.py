from pydantic import BaseModel, EmailStr


# ---------- AUTH ----------
class UserRegister(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------- USERS ----------
class UserCreate(BaseModel):
    email: EmailStr


class UserRead(BaseModel):
    id: int
    email: EmailStr

    class Config:
        from_attributes = True  # REQUIRED for SQLAlchemy → Pydantic


# ---------- PROJECTS ----------
class ProjectCreate(BaseModel):
    name: str
    description: str | None = None


class ProjectRead(BaseModel):
    id: int
    name: str
    description: str | None
    owner_id: int

    class Config:
        from_attributes = True


# ---------- TASKS ----------
class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    project_id: int


class TaskRead(BaseModel):
    id: int
    title: str
    description: str | None
    is_completed: bool
    project_id: int

    class Config:
        from_attributes = True
