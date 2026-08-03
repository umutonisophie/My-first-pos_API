from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db  
from services.supplier import SupplierService
from schemas.supplier import SupplierCreate, SupplierUpdate, SupplierRead

router = APIRouter(
    prefix="/suppliers",
    tags=["Suppliers"]
)

@router.post("/", response_model=SupplierRead, status_code=status.HTTP_201_CREATED)
def create_supplier(supplier_data: SupplierCreate, db: Session = Depends(get_db)):
    service = SupplierService(db)
    return service.create_supplier(supplier_data)


@router.get("/", response_model=list[SupplierRead])
def read_all_suppliers(db: Session = Depends(get_db)):
    service = SupplierService(db)
    return service.get_all_suppliers()


@router.get("/{supplier_id}", response_model=SupplierRead)
def read_supplier_by_id(supplier_id: int, db: Session = Depends(get_db)):
    service = SupplierService(db)
    return service.get_supplier(supplier_id)


@router.put("/{supplier_id}", response_model=SupplierRead)
def update_supplier(supplier_id: int, supplier_data: SupplierUpdate, db: Session = Depends(get_db)):
    service = SupplierService(db)
    return service.update_supplier(supplier_id, supplier_data)


@router.delete("/{supplier_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_supplier(supplier_id: int, db: Session = Depends(get_db)):
    service = SupplierService(db)
    service.delete_supplier(supplier_id)
    return None
