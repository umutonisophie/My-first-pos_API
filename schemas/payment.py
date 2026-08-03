from pydantic import BaseModel, ConfigDict
from decimal import Decimal

class PaymentBase(BaseModel):
    sale_id: int
    method: str
    amount_paid: Decimal  


class PaymentCreate(PaymentBase):
    pass


class PaymentUpdate(BaseModel):
    sale_id: int | None = None
    method: str | None = None
    amount_paid: Decimal | None = None


class PaymentRead(PaymentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
