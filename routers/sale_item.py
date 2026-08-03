from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db  
from services.sale_item import SaleItemService
from schemas.sale_item import SaleItemCreate, SaleItemUpdate, SaleItemRead

router = APIRouter(
    prefix="/sale-items",
    tags=["Sale Items"]
)

@router.post("/", response_model=SaleItemRead, status_code=status.HTTP_201_CREATED)
def create_sale_item(item_data: SaleItemCreate, db: Session = Depends(get_db)):
    service = SaleItemService(db)
    return service.create_sale_item(item_data)


@router.get("/", response_model=list[SaleItemRead])
def read_all_sale_items(db: Session = Depends(get_db)):
    service = SaleItemService(db)
    return service.get_all_sale_items()


@router.get("/{sale_item_id}", response_model=SaleItemRead)
def read_sale_item_by_id(sale_item_id: int, db: Session = Depends(get_db)):
    service = SaleItemService(db)
    return service.get_sale_item(sale_item_id)


@router.get("/sale/{sale_id}", response_model=list[SaleItemRead])
def read_items_by_sale_id(sale_id: int, db: Session = Depends(get_db)):
    service = SaleItemService(db)
    return service.get_items_by_sale(sale_id)


@router.put("/{sale_item_id}", response_model=SaleItemRead)
def update_sale_item(sale_item_id: int, item_data: SaleItemUpdate, db: Session = Depends(get_db)):
    service = SaleItemService(db)
    return service.update_sale_item(sale_item_id, item_data)


@router.delete("/{sale_item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sale_item(sale_item_id: int, db: Session = Depends(get_db)):
    service = SaleItemService(db)
    service.delete_sale_item(sale_item_id)
    return None
