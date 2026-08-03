from sqlalchemy.orm import Session
from models.product import Product
from decimal import Decimal

class ProductRepository:
    
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, product_id: int):
        return self.db.query(Product).filter(Product.id == product_id).first()

    def get_by_barcode(self, barcode: str):
        return self.db.query(Product).filter(Product.barcode == barcode).first()

    def get_all(self):
        return self.db.query(Product).all()

    def create(self,barcode: str, name: str, cost_price: Decimal, retail_price: Decimal, quantity: int, category_id: int, supplier_id: int):
        db_product = Product(
            id=id,
            barcode=barcode,
            name=name,
            cost_price=cost_price,
            retail_price=retail_price,
            quantity=quantity,
            category_id=category_id,
            supplier_id=supplier_id
        )
        self.db.add(db_product)
        self.db.commit()
        self.db.refresh(db_product)
        return db_product

    def update(self, product_id: int, barcode: str = None, name: str = None, cost_price: Decimal = None, retail_price: Decimal = None, quantity: int = None, category_id: int = None, supplier_id: int = None):
        db_product = self.get_by_id(product_id)
        if db_product:
            if barcode is not None: db_product.barcode = barcode
            if name is not None: db_product.name = name
            if cost_price is not None: db_product.cost_price = cost_price
            if retail_price is not None: db_product.retail_price = retail_price
            if quantity is not None: db_product.quantity = quantity
            if category_id is not None: db_product.category_id = category_id
            if supplier_id is not None: db_product.supplier_id = supplier_id
            
            self.db.commit()
            self.db.refresh(db_product)
            
            return db_product
        return None

    def delete(self, product_id: int):
        db_product = self.get_by_id(product_id)
        if db_product:
            self.db.delete(db_product)
            self.db.commit()
            return True
        return False
