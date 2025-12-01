from pydantic import BaseModel
from datetime import datetime

class Product(BaseModel):
    id: int
    name: str
    price: float

    class Config:
        from_attributes = True

class CustomerBase(BaseModel):
    country: str
    payment_method: str

class Customer(CustomerBase):
    id: int

    class Config:
        from_attributes = True

class Order(BaseModel):
    id: int
    customer_id: int
    product_id: int
    quantity: int
    total: float
    order_date: datetime | None = None

    class Config:
        from_attributes = True
