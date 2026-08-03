
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.sale import SaleRepository
from schemas.sale import SaleCreate, SaleUpdate

class SaleService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repo = SaleRepository(db)

    def get_sale(self, sale_id: int):
        sale = self.repo.get_by_id(sale_id)
        if not sale:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Sale transaction record with ID {sale_id} not found"
            )
        return sale

    def get_all_sales(self):
        return self.repo.get_all()

    def get_customer_history(self, customer_id: int):
        return self.repo.get_by_customer_id(customer_id)

    def create_sale(self, sale_data: SaleCreate):
        calculated_total = (sale_data.sub_total + sale_data.tax_amount) - sale_data.discount
        if sale_data.grand_total != calculated_total:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Financial invoice calculation mismatch! Expected Grand Total: {calculated_total}"
            )
        return self.repo.create(
            sub_total=sale_data.sub_total,
            tax_amount=sale_data.tax_amount,
            discount=sale_data.discount,
            grand_total=sale_data.grand_total,
            user_id=sale_data.user_id,
            customer_id=sale_data.customer_id
        )

    def update_sale(self, sale_id: int, sale_data: SaleUpdate):
        self.get_sale(sale_id)  
        return self.repo.update(
            sale_id=sale_id,
            sub_total=sale_data.sub_total,
            tax_amount=sale_data.tax_amount,
            discount=sale_data.discount,
            grand_total=sale_data.grand_total,
            user_id=sale_data.user_id,
            customer_id=sale_data.customer_id
        )

    def delete_sale(self, sale_id: int):
        self.get_sale(sale_id)  
        return self.repo.delete(sale_id)
