from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db  
from services.payment import PaymentService
from schemas.payment import PaymentCreate, PaymentUpdate, PaymentRead

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)

@router.post("/", response_model=PaymentRead, status_code=status.HTTP_201_CREATED)
def create_payment(payment_data: PaymentCreate, db: Session = Depends(get_db)):
    service = PaymentService(db)
    return service.create_payment(payment_data)


@router.get("/", response_model=list[PaymentRead])
def read_all_payments(db: Session = Depends(get_db)):
    service = PaymentService(db)
    return service.get_all_payments()


@router.get("/{payment_id}", response_model=PaymentRead)
def read_payment_by_id(payment_id: int, db: Session = Depends(get_db)):
    service = PaymentService(db)
    return service.get_payment(payment_id)


@router.get("/sale/{sale_id}", response_model=list[PaymentRead])
def read_payments_by_sale_id(sale_id: int, db: Session = Depends(get_db)):
    service = PaymentService(db)
    return service.get_payments_for_sale(sale_id)


@router.put("/{payment_id}", response_model=PaymentRead)
def update_payment(payment_id: int, payment_data: PaymentUpdate, db: Session = Depends(get_db)):
    service = PaymentService(db)
    return service.update_payment(payment_id, payment_data)


@router.delete("/{payment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_payment(payment_id: int, db: Session = Depends(get_db)):
    service = PaymentService(db)
    service.delete_payment(payment_id)
    return None
