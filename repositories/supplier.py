from sqlalchemy.orm import Session
from models.supplier import Supplier

class SupplierRepository:
    
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, supplier_id: int):
        return self.db.query(Supplier).filter(Supplier.id == supplier_id).first()

    def get_by_company_name(self, company_name: str):
        return self.db.query(Supplier).filter(Supplier.company_name == company_name).first()

    def get_all(self):
        return self.db.query(Supplier).all()

    def create(self, company_name: str, contact_name: str = None, phone: str = None, email: str = None):
        db_supplier = Supplier(
            company_name=company_name,
            contact_name=contact_name,
            phone=phone,
            email=email
        )
        self.db.add(db_supplier)
        self.db.commit()
        self.db.refresh(db_supplier)
        return db_supplier

    def update(self, supplier_id: int, company_name: str = None, contact_name: str = None, phone: str = None, email: str = None):
        db_supplier = self.get_by_id(supplier_id)
        if db_supplier:
            if company_name is not None: db_supplier.company_name = company_name
            if contact_name is not None: db_supplier.contact_name = contact_name
            if phone is not None: db_supplier.phone = phone
            if email is not None: db_supplier.email = email
            
            self.db.commit()
            self.db.refresh(db_supplier)
            return db_supplier
        return None

    def delete(self, supplier_id: int):
        db_supplier = self.get_by_id(supplier_id)
        if db_supplier:
            self.db.delete(db_supplier)
            self.db.commit()
            return True
        return False
