from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db  
from services.customer import CustomerService  
from schemas.customer import CustomerCreate, CustomerUpdate, CustomerRead

router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)

@router.post("/", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
def create_customer(customer_data: CustomerCreate, db: Session = Depends(get_db)):
    service = CustomerService(db)
    return service.create_customer(customer_data)


@router.get("/", response_model=list[CustomerRead])
def read_all_customers(db: Session = Depends(get_db)):
    service = CustomerService(db)
    return service.get_all_customers()


@router.get("/{customer_id}", response_model=CustomerRead)
def read_customer_by_id(customer_id: int, db: Session = Depends(get_db)):
    service = CustomerService(db)
    return service.get_customer(customer_id)


@router.put("/{customer_id}", response_model=CustomerRead)
def update_customer(customer_id: int, customer_data: CustomerUpdate, db: Session = Depends(get_db)):
    service = CustomerService(db)
    return service.update_customer(customer_id, customer_data)


@router.delete("/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    service = CustomerService(db)
    service.delete_customer(customer_id)
    return None
