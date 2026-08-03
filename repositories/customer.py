from sqlalchemy.orm import Session
from models.customer import Customer  

class CustomerRepository:
    
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, customer_id: int):
        return self.db.query(Customer).filter(Customer.id == customer_id).first()

    def get_all(self):
        return self.db.query(Customer).all()

    def create(self, first_name: str, last_name: str, Phone: str = None, loyality_points: int = 0):
        db_customer = Customer(
            first_name=first_name,
            last_name=last_name,
            Phone=Phone,
            loyality_points=loyality_points
        )
        self.db.add(db_customer)
        self.db.commit()
        self.db.refresh(db_customer)
        return db_customer

    def update(self, customer_id: int, first_name: str = None, last_name: str = None, Phone: str = None, loyality_points: int = None):
        db_customer = self.get_by_id(customer_id)
        if db_customer:
            if first_name is not None: db_customer.first_name = first_name
            if last_name is not None: db_customer.last_name = last_name
            if Phone is not None: db_customer.Phone = Phone
            if loyality_points is not None: db_customer.loyality_points = loyality_points
            
            self.db.commit()
            self.db.refresh(db_customer)
            return db_customer
        return None

    def delete(self, customer_id: int):
        db_customer = self.get_by_id(customer_id)
        if db_customer:
            self.db.delete(db_customer)
            self.db.commit()
            return True
        return False
