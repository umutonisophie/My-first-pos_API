from sqlalchemy.orm import Session
from models.sale import Sale
from decimal import Decimal

class SaleRepository:
    
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, sale_id: int):
        return self.db.query(Sale).filter(Sale.id == sale_id).first()

    def get_all(self):
        return self.db.query(Sale).all()

    def get_by_customer_id(self, customer_id: int):
        return self.db.query(Sale).filter(Sale.customer_id == customer_id).all()

    def create(self, sub_total: Decimal, tax_amount: Decimal, discount: Decimal, grand_total: Decimal, user_id: int, customer_id: int = None):
        db_sale = Sale(
            sub_total=sub_total,
            tax_amount=tax_amount,
            discount=discount,
            grand_total=grand_total,
            user_id=user_id,
            customer_id=customer_id
        )
        self.db.add(db_sale)
        self.db.commit()
        self.db.refresh(db_sale)
        return db_sale

    def update(self, sale_id: int, sub_total: Decimal = None, tax_amount: Decimal = None, discount: Decimal = None, grand_total: Decimal = None, user_id: int = None, customer_id: int = None):
        db_sale = self.get_by_id(sale_id)
        if db_sale:
            if sub_total is not None: db_sale.sub_total = sub_total
            if tax_amount is not None: db_sale.tax_amount = tax_amount
            if discount is not None: db_sale.discount = discount
            if grand_total is not None: db_sale.grand_total = grand_total
            if user_id is not None: db_sale.user_id = user_id
            if customer_id is not None: db_sale.customer_id = customer_id
            
            self.db.commit()
            self.db.refresh(db_sale)
            return db_sale
        return None

    def delete(self, sale_id: int):
        db_sale = self.get_by_id(sale_id)
        if db_sale:
            self.db.delete(db_sale)
            self.db.commit()
            return True
        return False
