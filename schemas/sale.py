from pydantic import BaseModel, ConfigDict
from decimal import Decimal
from datetime import datetime
from typing import Optional

class SaleBase(BaseModel):
    sub_total: Decimal
    tax_amount: Decimal
    discount: Decimal
    grand_total: Decimal
    user_id: int
    customer_id: Optional[int] = None


class SaleCreate(SaleBase):
    pass


class SaleUpdate(BaseModel):
    sub_total: Optional[Decimal] = None
    tax_amount: Optional[Decimal] = None
    discount: Optional[Decimal] = None
    grand_total: Optional[Decimal] = None
    user_id: Optional[int] = None
    customer_id: Optional[int] = None


class SaleRead(SaleBase):
    id: int
    sale_date: datetime

    model_config = ConfigDict(from_attributes=True)
