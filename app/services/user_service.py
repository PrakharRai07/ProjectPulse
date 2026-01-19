from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.repositories.user_repository import UserRepository

class UserService:
    @staticmethod
    def create_user(db: Session, email: str):
        try:
            user = UserRepository.create(db, email)
            db.commit()
            db.refresh(user)
            return user
        except IntegrityError:
            db.rollback()
            raise ValueError("EMAIL_ALREADY_EXISTS")

    @staticmethod
    def list_users(db: Session):
        return UserRepository.get_all(db)
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: int):
        user = UserRepository.get_by_id(db, user_id)
        if not user:
            raise ValueError("USER_NOT_FOUND")
        return user
