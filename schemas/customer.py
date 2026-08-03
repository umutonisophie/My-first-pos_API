from pydantic import BaseModel, ConfigDict
from typing import Optional

class CustomerBase(BaseModel):
    first_name: str
    last_name: str
    Phone: Optional[str] = None 
    loyality_points: int = 0     


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    Phone: Optional[str] = None
    loyality_points: Optional[int] = None


class CustomerRead(CustomerBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
