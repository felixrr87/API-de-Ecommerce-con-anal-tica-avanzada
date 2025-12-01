from fastapi import FastAPI
from app.routers import products, customers, analytics
from app.database import Base, engine

# Crear tablas si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Ecommerce Analytics API",
    description="API para análisis, ventas, productos y KPIs de un ecommerce",
    version="1.0.0"
)

# Routers con prefix en main.py
app.include_router(products.router, prefix="/products", tags=["Products"])
app.include_router(customers.router, prefix="/customers", tags=["Customers"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])

@app.get("/")
def home():
    return {"message": "Ecommerce API funcionando"}
