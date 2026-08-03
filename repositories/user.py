from sqlalchemy.orm import Session
from models.user import User

class UserRepository:
    
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: int):
        return self.db.query(User).filter(User.id == user_id).first()

    def get_by_username(self, username: str):
        return self.db.query(User).filter(User.username == username).first()

    def get_all(self):
        return self.db.query(User).all()

    def create(self, username: str, password: str, first_name: str, last_name: str, role: str):
        db_user = User(
            username=username,
            password=password, 
            first_name=first_name,
            last_name=last_name,
            role=role
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def update(self, user_id: int, username: str = None, password: str = None, first_name: str = None, last_name: str = None, role: str = None):
        db_user = self.get_by_id(user_id)
        if db_user:
            if username is not None: db_user.username = username
            if password is not None: db_user.password = password
            if first_name is not None: db_user.first_name = first_name
            if last_name is not None: db_user.last_name = last_name
            if role is not None: db_user.role = role
            
            self.db.commit()
            self.db.refresh(db_user)
            return db_user
        return None

    def delete(self, user_id: int):
        db_user = self.get_by_id(user_id)
        if db_user:
            self.db.delete(db_user)
            self.db.commit()
            return True
        return False
