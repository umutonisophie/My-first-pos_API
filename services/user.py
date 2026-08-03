from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.user import UserRepository
from schemas.user import UserCreate, UserUpdate

class UserService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repo = UserRepository(db)

    def get_user(self, user_id: int):
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User account with ID {user_id} not found"
            )
        return user

    def get_all_users(self):
        return self.repo.get_all()

    def create_user(self, user_data: UserCreate):
        existing_user = self.repo.get_by_username(user_data.username)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"The username '{user_data.username}' is already taken"
            )
        return self.repo.create(
            username=user_data.username,
            password=user_data.password,
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            role=user_data.role
        )

    def update_user(self, user_id: int, user_data: UserUpdate):
        self.get_user(user_id)  
        return self.repo.update(
            user_id=user_id,
            username=user_data.username,
            password=user_data.password,
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            role=user_data.role
        )

    def delete_user(self, user_id: int):
        self.get_user(user_id)  
        return self.repo.delete(user_id)
