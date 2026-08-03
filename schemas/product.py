from pydantic import BaseModel, ConfigDict
from decimal import Decimal
from typing import Optional

class ProductBase(BaseModel):
    barcode: str
    name: str
    cost_price: Decimal
    retail_price: Decimal
    quantity: int
    category_id: int
    supplier_id: int


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    barcode: Optional[str] = None
    name: Optional[str] = None
    cost_price: Optional[Decimal] = None
    retail_price: Optional[Decimal] = None
    quantity: Optional[int] = None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None


class ProductRead(ProductBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
