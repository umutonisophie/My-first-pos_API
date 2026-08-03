from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.supplier import SupplierRepository
from schemas.supplier import SupplierCreate, SupplierUpdate

class SupplierService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repo = SupplierRepository(db)

    def get_supplier(self, supplier_id: int):
        supplier = self.repo.get_by_id(supplier_id)
        if not supplier:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Supplier with ID {supplier_id} not found"
            )
        return supplier

    def get_all_suppliers(self):
        return self.repo.get_all()

    def create_supplier(self, supplier_data: SupplierCreate):
        existing_supplier = self.repo.get_by_company_name(supplier_data.company_name)
        if existing_supplier:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"A supplier company named '{supplier_data.company_name}' is already registered"
            )
        return self.repo.create(
            company_name=supplier_data.company_name,
            contact_name=supplier_data.contact_name,
            phone=supplier_data.phone,
            email=supplier_data.email
        )

    def update_supplier(self, supplier_id: int, supplier_data: SupplierUpdate):
        self.get_supplier(supplier_id)  
        return self.repo.update(
            supplier_id=supplier_id,
            company_name=supplier_data.company_name,
            contact_name=supplier_data.contact_name,
            phone=supplier_data.phone,
            email=supplier_data.email
        )

    def delete_supplier(self, supplier_id: int):
        self.get_supplier(supplier_id)  
        return self.repo.delete(supplier_id)
