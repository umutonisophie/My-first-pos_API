from sqlalchemy.orm import Session
from models.category import Category 

class CategoryRepository:
    
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, category_id: int):
        return self.db.query(Category).filter(Category.id == category_id).first()

    def get_all(self):
        return self.db.query(Category).all()

    def create(self, name: str, description: str = None):
        db_category = Category(name=name, description=description)
        self.db.add(db_category)
        self.db.commit()
        self.db.refresh(db_category)
        return db_category

    def update(self, category_id: int, name: str = None, description: str = None):
        db_category = self.get_by_id(category_id)
        if db_category:
            if name is not None: 
                db_category.name = name
            if description is not None: 
                db_category.description = description
            self.db.commit()
            self.db.refresh(db_category)
            return db_category
        return None

    def delete(self, category_id: int):
        db_category = self.get_by_id(category_id)
        if db_category:
            self.db.delete(db_category)
            self.db.commit()
            return True
        return False
