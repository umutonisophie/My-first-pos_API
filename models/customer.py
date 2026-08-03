

from sqlalchemy import(
     Column,
     Integer,
     String
     
)
from database import Base
from sqlalchemy.orm import relationship

class Customer(Base):
     __tablename__="customers"
     id=Column(Integer,primary_key=True,index=True)
     first_name=Column(String,nullable=False)
     last_name=Column(String,nullable=False)
     Phone=Column(String,nullable=True)
     loyality_points=Column(Integer,nullable=False)
     sales=relationship("Sale",back_populates="customer")
     