from sqlalchemy.orm import Session
from models.payment import Payment
from decimal import Decimal

class PaymentRepository:
    
    def __init__(self, db: Session):
        """Initializes the repository with an active database connection session."""
        self.db = db

    def get_by_id(self, payment_id: int):
        return self.db.query(Payment).filter(Payment.id == payment_id).first()

    def get_all(self):
        return self.db.query(Payment).all()

    def get_by_sale_id(self, sale_id: int):
        return self.db.query(Payment).filter(Payment.sale_id == sale_id).all()

    def create(self, sale_id: int, method: str, amount_paid: Decimal):
        db_payment = Payment(
            sale_id=sale_id,
            method=method,
            amount_paid=amount_paid
        )
        self.db.add(db_payment)
        self.db.commit()
        self.db.refresh(db_payment)
        return db_payment

    def update(self, payment_id: int, sale_id: int = None, method: str = None, amount_paid: Decimal = None):
        db_payment = self.get_by_id(payment_id)
        if db_payment:
            if sale_id is not None: db_payment.sale_id = sale_id
            if method is not None: db_payment.method = method
            if amount_paid is not None: db_payment.amount_paid = amount_paid
            
            self.db.commit()
            self.db.refresh(db_payment)
            return db_payment
        return None

    def delete(self, payment_id: int):
        db_payment = self.get_by_id(payment_id)
        if db_payment:
            self.db.delete(db_payment)
            self.db.commit()
            return True
        return False
