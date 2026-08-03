from sqlalchemy.orm import Session
from models.receipt import Receipt

class ReceiptRepository:
    
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, receipt_id: int):
        return self.db.query(Receipt).filter(Receipt.id == receipt_id).first()

    def get_by_receipt_no(self, receipt_no: str):
        return self.db.query(Receipt).filter(Receipt.receipt_no == receipt_no).first()

    def get_all(self):
        return self.db.query(Receipt).all()

    def create(self, receipt_no: str, sale_id: int):
        db_receipt = Receipt(
            receipt_no=receipt_no,
            sale_id=sale_id
        )
        self.db.add(db_receipt)
        self.db.commit()
        self.db.refresh(db_receipt)
        return db_receipt

    def update(self, receipt_id: int, receipt_no: str = None, sale_id: int = None):
        db_receipt = self.get_by_id(receipt_id)
        if db_receipt:
            if receipt_no is not None: db_receipt.receipt_no = receipt_no
            if sale_id is not None: db_receipt.sale_id = sale_id
            
            self.db.commit()
            self.db.refresh(db_receipt)
            return db_receipt
        return None

    def delete(self, receipt_id: int):
        db_receipt = self.get_by_id(receipt_id)
        if db_receipt:
            self.db.delete(db_receipt)
            self.db.commit()
            return True
        return False
