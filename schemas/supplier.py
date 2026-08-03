from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional

class SupplierBase(BaseModel):
    company_name: str
    contact_name: Optional[str] = None
    phone: str
    email: Optional[EmailStr] = None  


class SupplierCreate(SupplierBase):
    pass


class SupplierUpdate(BaseModel):
    company_name: Optional[str] = None
    contact_name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None


class SupplierRead(SupplierBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
