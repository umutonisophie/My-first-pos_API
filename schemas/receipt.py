from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class ReceiptBase(BaseModel):
    receipt_no: str
    sale_id: int


class ReceiptCreate(ReceiptBase):
    pass


class ReceiptUpdate(BaseModel):
    receipt_no: Optional[str] = None
    sale_id: Optional[int] = None


class ReceiptRead(ReceiptBase):
    id: int
    issue_date: datetime  

    model_config = ConfigDict(from_attributes=True)
