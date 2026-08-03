from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db  
from services.receipt import ReceiptService

from schemas.receipt import ReceiptCreate, ReceiptUpdate, ReceiptRead


router = APIRouter(
    prefix="/receipts",
    tags=["Receipts"]
)

@router.post("/", response_model=ReceiptRead, status_code=status.HTTP_201_CREATED)
def create_receipt(receipt_data: ReceiptCreate, db: Session = Depends(get_db)):
    service = ReceiptService(db)
    return service.create_receipt(receipt_data)


@router.get("/", response_model=list[ReceiptRead])
def read_all_receipts(db: Session = Depends(get_db)):
    service = ReceiptService(db)
    return service.get_all_receipts()


@router.get("/{receipt_id}", response_model=ReceiptRead)
def read_receipt_by_id(receipt_id: int, db: Session = Depends(get_db)):
    service = ReceiptService(db)
    return service.get_receipt(receipt_id)


@router.put("/{receipt_id}", response_model=ReceiptRead)
def update_receipt(receipt_id: int, receipt_data: ReceiptUpdate, db: Session = Depends(get_db)):
    service = ReceiptService(db)
    return service.update_receipt(receipt_id, receipt_data)


@router.delete("/{receipt_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_receipt(receipt_id: int, db: Session = Depends(get_db)):
    service = ReceiptService(db)
    service.delete_receipt(receipt_id)
    return None
