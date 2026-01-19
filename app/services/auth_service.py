from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password, create_access_token
from app.repositories.user_repository import UserRepository

class AuthService:
    @staticmethod
    def register(db: Session, email: str, password: str):
        hashed = hash_password(password)
        user = UserRepository.create(db, email=email)
        user.hashed_password = hashed
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def login(db: Session, email: str, password: str):
        user = UserRepository.get_by_email(db, email)
        if not user or not verify_password(password, user.hashed_password):
            raise ValueError("INVALID_CREDENTIALS")

        token = create_access_token({"sub": str(user.id)})
        return token
