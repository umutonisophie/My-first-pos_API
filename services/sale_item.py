from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.sale_item import SaleItemRepository
from schemas.sale_item import SaleItemCreate, SaleItemUpdate

class SaleItemService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repo = SaleItemRepository(db)

    def get_sale_item(self, sale_item_id: int):
        sale_item = self.repo.get_by_id(sale_item_id)
        if not sale_item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Sale item line with ID {sale_item_id} not found"
            )
        return sale_item

    def get_items_by_sale(self, sale_id: int):
        return self.repo.get_by_sale_id(sale_id)

    def get_all_sale_items(self):
        return self.repo.get_all()

    def create_sale_item(self, item_data: SaleItemCreate):
        calculated_total = item_data.quantity * item_data.unit_price
        if item_data.line_total != calculated_total:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Line total mathematical mismatch. Expected {calculated_total}, received {item_data.line_total}"
            )
        return self.repo.create(
            sale_id=item_data.sale_id,
            product_id=item_data.product_id,
            quantity=item_data.quantity,
            unit_price=item_data.unit_price,
            line_total=item_data.line_total
        )

    def update_sale_item(self, sale_item_id: int, item_data: SaleItemUpdate):
        current_item = self.get_sale_item(sale_item_id)  
        
        qty = item_data.quantity if item_data.quantity is not None else current_item.quantity
        price = item_data.unit_price if item_data.unit_price is not None else current_item.unit_price
        calculated_total = qty * price

        return self.repo.update(
            sale_item_id=sale_item_id,
            sale_id=item_data.sale_id,
            product_id=item_data.product_id,
            quantity=item_data.quantity,
            unit_price=item_data.unit_price,
            line_total=calculated_total
        )

    def delete_sale_item(self, sale_item_id: int):
        self.get_sale_item(sale_item_id)  
        return self.repo.delete(sale_item_id)
