from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.customer import CustomerRepository  
from schemas.customer import CustomerCreate, CustomerUpdate  

class CustomerService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repo = CustomerRepository(db)

    def get_customer(self, customer_id: int):
        customer = self.repo.get_by_id(customer_id)
        if not customer:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Customer with ID {customer_id} not found"
            )
        return customer

    def get_all_customers(self):
        return self.repo.get_all()

    def create_customer(self, customer_data: CustomerCreate):
        return self.repo.create(
            first_name=customer_data.first_name,
            last_name=customer_data.last_name,
            Phone=customer_data.Phone,
            loyality_points=customer_data.loyality_points
        )

    def update_customer(self, customer_id: int, customer_data: CustomerUpdate):
        self.get_customer(customer_id)  
        return self.repo.update(
            customer_id=customer_id,
            first_name=customer_data.first_name,
            last_name=customer_data.last_name,
            Phone=customer_data.Phone,
            loyality_points=customer_data.loyality_points
        )

    def delete_customer(self, customer_id: int):
        self.get_customer(customer_id)  
        return self.repo.delete(customer_id)
