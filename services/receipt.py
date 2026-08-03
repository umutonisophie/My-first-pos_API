from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.receipt import ReceiptRepository
from schemas.receipt import ReceiptCreate, ReceiptUpdate

class ReceiptService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repo = ReceiptRepository(db)

    def get_receipt(self, receipt_id: int):
        receipt = self.repo.get_by_id(receipt_id)
        if not receipt:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Receipt with ID {receipt_id} not found"
            )
        return receipt

    def get_all_receipts(self):
        return self.repo.get_all()

    def create_receipt(self, receipt_data: ReceiptCreate):
        existing_receipt = self.repo.get_by_receipt_no(receipt_data.receipt_no)
        if existing_receipt:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Receipt number '{receipt_data.receipt_no}' has already been issued"
            )
        return self.repo.create(
            receipt_no=receipt_data.receipt_no,
            sale_id=receipt_data.sale_id
        )

    def update_receipt(self, receipt_id: int, receipt_data: ReceiptUpdate):
        self.get_receipt(receipt_id)  
        return self.repo.update(
            receipt_id=receipt_id,
            receipt_no=receipt_data.receipt_no,
            sale_id=receipt_data.sale_id
        )

    def delete_receipt(self, receipt_id: int):
        self.get_receipt(receipt_id)  
        return self.repo.delete(receipt_id)
