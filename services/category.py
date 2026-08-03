from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.category import CategoryRepository  
from schemas.category import CategoryCreate, CategoryUpdate  

class CategoryService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repo = CategoryRepository(db)

    def get_category(self, category_id: int):
        category = self.repo.get_by_id(category_id)
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Category with ID {category_id} not found"
            )
        return category

    def get_all_categories(self):
        return self.repo.get_all()

    def create_category(self, category_data: CategoryCreate):
        return self.repo.create(
            name=category_data.name, 
            description=category_data.description
        )

    def update_category(self, category_id: int, category_data: CategoryUpdate):
        self.get_category(category_id)  # Throws 404 automatically if missing
        return self.repo.update(
            category_id=category_id,
            name=category_data.name,
            description=category_data.description
        )

    def delete_category(self, category_id: int):
        self.get_category(category_id)  # Throws 404 automatically if missing
        return self.repo.delete(category_id)
