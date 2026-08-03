from fastapi import FastAPI
from database import engine, Base

from models.category import Category
from models.customer import Customer
from models.payment import Payment
from models.product import Product
from models.receipt import Receipt
from models.sale_item import SaleItem
from models.sale import Sale
from models.supplier import Supplier
from models.user import User

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sophie’s Cars Dealership",
    description="A complete production-ready layered architecture API",
    version="1.0.0"
)

# Route imports
from routers.category import router as category_router
from routers.customer import router as customer_router
from routers.payment import router as payment_router
from routers.product import router as product_router
from routers.receipt import router as receipt_router
from routers.sale_item import router as sale_item_router
from routers.sale import router as sale_router
from routers.supplier import router as supplier_router
from routers.user import router as user_router

# Include routers
app.include_router(category_router)
app.include_router(customer_router)
app.include_router(payment_router)
app.include_router(product_router)
app.include_router(receipt_router)
app.include_router(sale_item_router)
app.include_router(sale_router)
app.include_router(supplier_router)
app.include_router(user_router)

@app.get("/", tags=["Root"])
def root_status_check():
    return {
        "status": "online",
        "message": "Store Point of Sale API running perfectly!"
    }
