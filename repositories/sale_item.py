from sqlalchemy.orm import Session
from models.sale_item import SaleItem
from decimal import Decimal

class SaleItemRepository:
    
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, sale_item_id: int):
        return self.db.query(SaleItem).filter(SaleItem.id == sale_item_id).first()

    def get_by_sale_id(self, sale_id: int):
        return self.db.query(SaleItem).filter(SaleItem.sale_id == sale_id).all()

    def get_all(self):
        return self.db.query(SaleItem).all()

    def create(self, sale_id: int, product_id: int, quantity: int, unit_price: Decimal, line_total: Decimal):
        db_sale_item = SaleItem(
            sale_id=sale_id,
            product_id=product_id,
            quantity=quantity,
            unit_price=unit_price,
            line_total=line_total
        )
        self.db.add(db_sale_item)
        self.db.commit()
        self.db.refresh(db_sale_item)
        return db_sale_item

    def update(self, sale_item_id: int, sale_id: int = None, product_id: int = None, quantity: int = None, unit_price: Decimal = None, line_total: Decimal = None):
        db_sale_item = self.get_by_id(sale_item_id)
        if db_sale_item:
            if sale_id is not None: db_sale_item.sale_id = sale_id
            if product_id is not None: db_sale_item.product_id = product_id
            if quantity is not None: db_sale_item.quantity = quantity
            if unit_price is not None: db_sale_item.unit_price = unit_price
            if line_total is not None: db_sale_item.line_total = line_total
            
            self.db.commit()
            self.db.refresh(db_sale_item)
            return db_sale_item
        return None

    def delete(self, sale_item_id: int):
        db_sale_item = self.get_by_id(sale_item_id)
        if db_sale_item:
            self.db.delete(db_sale_item)
            self.db.commit()
            return True
        return False
