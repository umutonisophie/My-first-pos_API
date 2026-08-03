from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db  
from services.sale import SaleService
from schemas.sale import SaleCreate, SaleUpdate, SaleRead

router = APIRouter(
    prefix="/sales",
    tags=["Sales"]
)

@router.post("/", response_model=SaleRead, status_code=status.HTTP_201_CREATED)
def create_sale(sale_data: SaleCreate, db: Session = Depends(get_db)):
    service = SaleService(db)
    return service.create_sale(sale_data)


@router.get("/", response_model=list[SaleRead])
def read_all_sales(db: Session = Depends(get_db)):
    service = SaleService(db)
    return service.get_all_sales()


@router.get("/{sale_id}", response_model=SaleRead)
def read_sale_by_id(sale_id: int, db: Session = Depends(get_db)):
    service = SaleService(db)
    return service.get_sale(sale_id)


@router.get("/customer/{customer_id}", response_model=list[SaleRead])
def read_sales_by_customer(customer_id: int, db: Session = Depends(get_db)):
    service = SaleService(db)
    return service.get_customer_history(customer_id)


@router.put("/{sale_id}", response_model=SaleRead)
def update_sale(sale_id: int, sale_data: SaleUpdate, db: Session = Depends(get_db)):
    service = SaleService(db)
    return service.update_sale(sale_id, sale_data)


@router.delete("/{sale_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sale(sale_id: int, db: Session = Depends(get_db)):
    service = SaleService(db)
    service.delete_sale(sale_id)
    return None
