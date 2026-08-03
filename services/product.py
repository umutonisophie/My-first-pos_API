from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.product import ProductRepository
from schemas.product import ProductCreate, ProductUpdate

class ProductService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repo = ProductRepository(db)

    def get_product(self, product_id: int):
        product = self.repo.get_by_id(product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with ID {product_id} not found"
            )
        return product

    def get_all_products(self):
        return self.repo.get_all()

    def create_product(self, product_data: ProductCreate):
        existing_product = self.repo.get_by_barcode(product_data.barcode)
        if existing_product:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"A product with barcode '{product_data.barcode}' already exists"
            )
        return self.repo.create(
            barcode=product_data.barcode,
            name=product_data.name,
            cost_price=product_data.cost_price,
            retail_price=product_data.retail_price,
            quantity=product_data.quantity,
            category_id=product_data.category_id,
            supplier_id=product_data.supplier_id
        )

    def update_product(self, product_id: int, product_data: ProductUpdate):
        self.get_product(product_id) 
        return self.repo.update(
            product_id=product_id,
            barcode=product_data.barcode,
            name=product_data.name,
            cost_price=product_data.cost_price,
            retail_price=product_data.retail_price,
            quantity=product_data.quantity,
            category_id=product_data.category_id,
            supplier_id=product_data.supplier_id
        )

    def delete_product(self, product_id: int):
        self.get_product(product_id)  
        return self.repo.delete(product_id)
