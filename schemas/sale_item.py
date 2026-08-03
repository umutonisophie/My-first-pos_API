from pydantic import BaseModel, ConfigDict
from decimal import Decimal
from typing import Optional

class SaleItemBase(BaseModel):
    sale_id: int
    product_id: int
    quantity: int
    unit_price: Decimal
    line_total: Decimal  


class SaleItemCreate(SaleItemBase):
    pass


class SaleItemUpdate(BaseModel):
    sale_id: Optional[int] = None
    product_id: Optional[int] = None
    quantity: Optional[int] = None
    unit_price: Optional[Decimal] = None
    line_total: Optional[Decimal] = None


class SaleItemRead(SaleItemBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
