from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.payment import PaymentRepository
from schemas.payment import PaymentCreate, PaymentUpdate

class PaymentService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repo = PaymentRepository(db)

    def get_payment(self, payment_id: int):
        payment = self.repo.get_by_id(payment_id)
        if not payment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Payment record with ID {payment_id} not found"
            )
        return payment

    def get_all_payments(self):
        return self.repo.get_all()

    def get_payments_for_sale(self, sale_id: int):
        return self.repo.get_by_sale_id(sale_id)

    def create_payment(self, payment_data: PaymentCreate):
        return self.repo.create(
            sale_id=payment_data.sale_id,
            method=payment_data.method,
            amount_paid=payment_data.amount_paid
        )

    def update_payment(self, payment_id: int, payment_data: PaymentUpdate):
        self.get_payment(payment_id)  
        return self.repo.update(
            payment_id=payment_id,
            sale_id=payment_data.sale_id,
            method=payment_data.method,
            amount_paid=payment_data.amount_paid
        )

    def delete_payment(self, payment_id: int):
        self.get_payment(payment_id) 
        return self.repo.delete(payment_id)
